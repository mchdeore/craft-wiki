# Agent bot

The CRAFT repository runs an automated agent (the "bot") on self-hosted runners at `fnhub` (two) and `fntophub` (one). It reviews pull requests, responds to the owner's commands, and keeps the wiki up to date — but never deploys or merges on its own.

## What the bot does

The bot processes every non-draft pull request automatically and reacts to commands from the repository owner. It runs in three modes: review (always), commands (on request), and wiki updates (periodic).

### Pull request review

Every non-draft pull request, on each push:

1. The reviewer role (`gpt-5.4`, set as `AGENT_REVIEW_MODEL`) critiques the change against the owner ideals, decisions and the context pack. It posts one review comment per finding and a summary comment.
2. If only minor or nit findings remain, the bot labels the pull request `agent-approved`. The merge gate on fntophub (`.dx/gate`) merges it once all checks pass and all threads are resolved.
3. Otherwise, the bot labels it `needs-owner`, assigns the owner, requests the owner's review, and sends a Discord alert. No automatic fix runs.

The bot never edits a pull request, never merges directly, and never weakens a test.

### Commands (owner only)

The owner triggers these by commenting `/agent` on an issue or pull request:

- **`/agent fix [direction]`** — fixes the pull request. The fixer (`AGENT_MODEL`, about US$3) follows the owner's direction and then addresses every open review thread: reproduces or refutes each, fixes with a test, replies and resolves. The checks run on fntophub and the push triggers a fresh review.
- **`/agent ship`** — merges as the owner. On a pull request: runs every check (at most 3 fix rounds, about US$4), then squash-merges, deletes the branch, closes the linked issue, and resolves threads. On an issue: builds a ticket first. One Discord message sent at the end. The bot never deploys — the auto-release timer ships `main` within 15 minutes.
- **`/agent tix`** — builds a ticket from an issue. First runs the standalone ticket check; if it passes, the builder creates a pull request with the ticket.
- **`/agent veto <comments>`** — remakes an issue or pull request to match the owner's comments, logs the veto in `decisions.md`, and supersedes old issues.
- **`/agent ideals <change>`** — edits `.github/agent/ideals.md`, raises the version, and opens a pull request.
- **`/agent triage`** — tidies open issues into standalone tickets, linking them to a tracking issue. Never touches the React port tickets.
- **`/agent wiki [notes]`** — runs a full wiki update immediately.
- **`/agent cancel`** — stops queued or running jobs for the item.

### Wiki updates

After every fifth merge to `main`, the wiki is rewritten in full. The Quickview page's figures are computed by `agent/quickview.py`; the other pages are written by the wiki model (`AGENT_WIKI_MODEL`). All pages follow `EDITING.md` and the facts gathered from the code.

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
| Runners | fnhub (two, CI labelled `ci`/`big` also runs agent jobs), fntophub (one, also merge gate and ledger) |
| Models | `AGENT_MODEL`, `AGENT_REVIEW_MODEL`, `AGENT_WIKI_MODEL` (owner's Azure); no GitHub Models |
| Agent version | Pinned in `agent/versions.env` |
| Command-line agents | Pinned in `agent/versions.env` |
| Spend cap | C$500 in all (US$350.48 at Dec 4 rate), shared with the React port (`AGENT_CAP`) |
| Warnings | 80% spent = Discord warning; 100% = commands refused |
| Tokens | `OWNER_TOKEN` (for GitHub writes), `AGENT_API_KEY` (for model calls) |
| Context | Copied from `main` at job start; falls back to `~/agent-work/context-lkg` if broken |
| Ledger | On fntophub, both fnhub runners read and write to it over ssh (`agent/ledger.py`) |
| Concurrency | One item's runs behind each other per workflow; different items run at the same time on different runners |

## Where the bot's rules live

All of the bot's configuration is in the repository:

| Path | Purpose |
|---|---|
| `AGENTS.md` | Shared rules for all coding agents |
| `.github/agent/` | Ideals (`ideals.md`, IDs I1‑I7), decisions (`decisions.md`), deps (`deps.md`), roles (one per command), playbooks, output schemas |
| `.github/workflows/agent.yml` | The agent's main workflow |
| `agent/run.sh` | Wrapper: one entry per model, one result shape, one ledger |
| `.github/workflows/agent-review.yml` | The review-only loop (critique, label, notify) |
| `.github/workflows/agent-health.yml` | Daily health check |
| `.github/workflows/agent-watch.yml` | Re-queue stuck items |
| `.github/agent/RUNBOOK.md` | What each alert means |

## The review flow (diagram)

```mermaid
flowchart LR
    A[Pull request opened or pushed] --> B{Review}
    B -->|Only nits or nothing| C[agent-approved]
    C --> D[Merge gate merges]
    B -->|Needs owner| E[needs-owner]
    E --> F[Owner reviews]
    F --> G{/agent fix or /agent ship}
    G -->|fix| H[Fixer resolves threads]
    H --> A
    G -->|ship| I[Checks pass?
    at most 3 rounds]
    I -->|Yes| J[Squash merge,
    close issue, delete branch]
    I -->|No| K[ship-failed
    one comment]
```

## Reliability

The bot runs unattended:

- Rate limits are waited out and runs resumed.
- Missing deployments use `*_FALLBACK` variables.
- A refused key or token stops with one Discord alert.
- Context pack is checked per job; last good copy is kept in `~/agent-work/context-lkg`.
- Reruns continue from the state in the summary comment.
- Stuck items are re-queued once.
- `/agent cancel` stops a job.
- Daily health check (`agent-health.yml`) verifies everything.
- Runner hooks wait for free memory and disk and clean up after each job (`scripts/runner/`).
- If fnhub is down, fntophub's runner takes the `ci` label back until fnhub returns.

## Quickview (agent-bot facts)

| Metric | Value |
|---|---|
| Agent spend this month | C$132.58 (US$92.94) |
| Context stamp (this run) | `ideals v2 · decisions 2026-12-04 · deps a6834f0 · pack bbbf222` |
| Last 5 merges | `eec6d96` (spend cap), `62cbbb6` (e2e copy), `da8bdd3` (runners), `a002d8b` (wiki ship), `5d48382` (Discord) |
| Last release | `release-2026-12-03-4` |
