---
# Agent bot

The CRAFT repository runs an automated agent (the "bot") on self-hosted runners on two machines: the CI machine (two) and the main machine (one). It reviews pull requests, responds to the owner's commands, and keeps the official documentation up to date — but never deploys or merges on its own.

## What the bot does

The bot processes every non-draft pull request automatically and reacts to commands from the repository owner. It runs in three modes: review (always), commands (on request), and wiki updates (periodic).

### Pull request review

Every non-draft pull request, on each push:

1. The reviewer role (`gpt-5.4`, set as `AGENT_REVIEW_MODEL`) critiques the change against the owner ideals, decisions and the context pack. It posts one review comment per finding and a summary comment.
2. If only minor or nit findings remain, the bot labels the pull request `agent-approved`. The merge gate on the main machine (`.dx/gate`) merges it once all checks pass and all threads are resolved.
3. Otherwise, it starts an automatic `/agent fix` (at most AGENT_AUTOFIX_ROUNDS, default 2), then `agent-stuck` for the orchestrator. Every choice or assumption is recorded in a "Decisions I made" table or a "Decision recorded" comment. The bot never waits on the owner.

Every action leaves a short comment in the item's history: a "🔍 Reviewing…" at the start and the result at the end ("✅ Review: nothing found, merging.", the findings, or the failure). There is no Discord.

The bot never edits a pull request, never merges directly, and never weakens a test.

### Commands (owner only)

The owner triggers these by commenting `/agent` on an issue or pull request:

- **`/agent fix [direction]`** — fixes the pull request. The fixer (`AGENT_MODEL`, about US$3) follows the owner's direction and then addresses every open review thread: reproduces or refutes each, fixes with a test, replies and resolves. The checks run on the runner and the push triggers a fresh review.
- **`/agent ship`** — merges as the owner. On a pull request: runs every check (at most 3 fix rounds, about US$4), then squash-merges, deletes the branch, closes the linked issue, and resolves threads. On an issue: builds a ticket first. The bot never deploys — the auto-release timer ships `main` within 15 minutes. One line in the item's history at the end.
- **`/agent tix`** — builds a ticket from an issue. First runs the standalone ticket check; if it passes, the builder creates a pull request with the ticket.
- **`/agent veto <comments>`** — remakes an issue or pull request to match the owner's comments, logs the veto in `decisions.md`, and supersedes old issues (at most five child tickets).
- **`/agent ideals <change>`** — edits `.github/agent/ideals.md`, raises the version, and opens a pull request.
- **`/agent triage`** — tidies open issues into standalone tickets; opens no tracking issue (what remains is folded into its comment). Never touches the React port tickets. Runs by itself every Monday.
- **`/agent wiki [notes]`** — runs a full wiki update immediately.
- **`/agent cancel`** — stops queued or running jobs for the item and removes working labels.

### Wiki updates

After every fifth merge to `main`, the wiki is rewritten in full. The Quickview page's figures are computed by `agent/quickview.py`; the other pages are written by the wiki model (`AGENT_WIKI_MODEL`) against the facts gathered from the code. All pages follow `EDITING.md`. Pages published from `wiki/` by pull requests (e.g. #1149) are linked from the wiki Home.

### Background housekeeping

`agent/watch.py tidy` runs every 30 minutes and on every closed pull request (no model). It keeps status true: closed items lose the bot's working labels, an issue a merged pull request closes is closed, and every open item sits in a milestone.

## What the bot does not do

- Never deploys or ships to production, staging, or any Kubernetes namespace (`craft`, `craft-gate-db`).
- Never touches the gate database.
- Never pushes to `main` or `production`, never force-pushes.
- Never merges by itself — only on `/agent ship`, acting as the owner.
- Never changes `app/design/` or access rules without an owner decision.
- Never reads secrets, tokens or passwords (except the job's own seed).

## How the bot is powered

| Aspect | Detail |
|---|---|
| Runners | The CI machine (two, CI labelled `ci`/`big` also runs agent jobs), the main machine (one, also merge gate and ledger) |
| Models | `AGENT_MODEL`, `AGENT_REVIEW_MODEL`, `AGENT_WIKI_MODEL` (hosted for the owner); no GitHub Models |
| Command-line agents | Pinned in `agent/versions.env` |
| Spend cap | C$500 in all (US$350.48 at Dec 4 rate), shared with the React port (`AGENT_CAP`). Each run reserves its limit in the shared ledger before its model call. |
| Warnings | 80% spent = alert; 100% = commands refused |
| Tokens | `OWNER_TOKEN` (for GitHub writes), `AGENT_API_KEY` (for model calls) |
| Context | Copied from `main` at job start; falls back to `~/agent-work/context-lkg` if broken; re-review focuses on commits after the last finished review and sees open threads |
| Ledger | On the main machine; the CI machine's runners read and write to it over ssh (`agent/ledger.py`). An unreadable ledger holds the run. |
| Concurrency | One item's runs behind each other per workflow; different items run at the same time on different runners |

## Where the bot's rules live

All of the bot's configuration is in the repository:

| Path | Purpose |
|---|---|
| `AGENTS.md` | Shared rules for all coding agents |
| `.github/agent/` | Ideals (`ideals.md`, IDs I1‑I15), decisions (`decisions.md`), deps (`deps.md`), roles (one per command), playbooks, output schemas |
| `.github/workflows/agent.yml` | The agent's main workflow |
| `agent/run.sh` | Wrapper: one entry per model, one result shape, one ledger |
| `.github/workflows/agent-health.yml` | Daily health check |
| `.github/workflows/agent-watch.yml` | Re-queue stuck items, run `agent/watch.py tidy` |
| `.github/agent/RUNBOOK.md` | What each alert means |

## The review flow (diagram)

```mermaid
flowchart LR
    A[Pull request opened or pushed] --> B{Review}
    B -->|Only nits or nothing| C[agent-approved]
    C --> D[Merge gate merges]
    B -->|Needs fix| E[Automatic /agent fix
    up to 2 rounds]
    E --> A
    E -->|Stuck| F[agent-stuck]
    F --> G[Owner reviews]
    G --> H{/agent fix or /agent ship}
    H -->|fix| I[Fixer resolves threads]
    I --> A
    H -->|ship| J[Checks pass?
    at most 3 rounds]
    J -->|Yes| K[Squash merge,
    close issue, delete branch]
    J -->|No| L[ship-failed
    one comment]
```

## Reliability

The bot runs unattended:

- Rate limits are waited out and runs resumed.
- Missing deployments use `*_FALLBACK` variables.
- A refused key or token stops with one alert on the alerts issue (`vars.AGENT_ALERTS_ISSUE`). There is no Discord.
- Context pack is checked per job; last good copy is kept in `~/agent-work/context-lkg`.
- Reruns continue from the state in the summary comment.
- Stuck items are re-queued once.
- `/agent cancel` stops a job.
- Daily health check (`agent-health.yml`) verifies everything.
- Runner hooks wait for free memory and disk and clean up after each job (`scripts/runner/`).
- If the CI machine is down, the main machine's runner takes the `ci` label back until the CI machine returns.

## Quickview (agent-bot facts)

| Metric | Value |
|---|---|
| Agent spend this month | C$1,178.62 (US$829.25) |
| Context stamp (this run) | `ideals v4 · decisions 2026-12-06 · deps 8c98cf3 · pack 97f358e` |
| Last 5 merges | `49eebdc5` (Build design library), `3a5763ab` (Demo separation), `0ea96c17` (Reduce startup work), `7e77c4f8` (Rename Demo chip), `0efbcd6c` (Resolve log reads) |
| Last release | `release-2026-12-06-13` |
| Open issues | Owner-request: 24, ui: 9, build-lane-2: 6, store: 5, security: 3, sprout: 3, tracking: 2, needs-owner: 1, owner-approved: 1, values: 1 |
| Back-end cases | 474 |
| Lines of code | app/: 23,320; web/: 42,149 |
