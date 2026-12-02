# Agents and automation

Most of the work on CRAFT is done by agents. The owner decides what is built and checks each agent's result. This page says who does what, where each is defined, and how it is started and stopped. How a change ships is on [development](development.md#how-a-change-ships).

## Who does what

| Agent | Role | Defined in | Runs on |
|---|---|---|---|
| Claude Code, the owner's sessions | the orchestrator: plans, hands out work, runs the live site, makes the owner-approved changes, and checks every other agent's result | the owner's sessions | the owner's computer |
| Claude reviewer | reviews every pull request for bugs and simpler code, the judgement before a merge; paid from Anthropic Console credits; its comments show as the owner's when the secret `OWNER_TOKEN` is set | `.github/workflows/claude.yml`, job `review` | GitHub Actions |
| Merge gate | mechanical: every 5 minutes it tests each open pull request merged onto main with the four checks, and squash-merges what passes, once the review has finished and every thread is resolved | `.dx/gate/` in the code | the development server |
| Claude Console agents | deep audits now and then, on the API credits: the "CRAFT auditor" reads one area, proves bugs, and writes findings that become issues labelled `bug-hunter`; persona reviews, such as "Harold, 80", critique how easy it is to use. One run is one area, with a budget | the Anthropic Console, deployment "Bug_hunter_deployment" | Anthropic's cloud |
| Kiro | the main builder. Long jobs, each a systemd user unit: `kiro-fix` (bug-hunter issues, one pull request each), `kiro-explore` (features with no tests), `kiro-docs` (richer demo data) and `kiro-perf` (speed, load and stress tests). It never merges | a prompt for each job, on the development server | the development server |
| Cursor bot | on demand only: "cursor-bot" in a comment on an issue fixes it; on a pull request it cleans it up (threads, conflicts, failing checks). One thing per run. It never merges | a Cursor automation, "cursor bot" | Cursor's cloud |
| Cursor, the editor's agent with a browser | the only agent that uses the screens in a real browser: walkthroughs, and passes on how easy it is to use and how fast it answers | prompts the owner keeps, such as `cursor-usability.md` | the owner's Cursor |
| Copilot, through GitHub Models | updates this site once a day from what main changed in the last day, committing as the owner | `.github/workflows/wiki.yml` | GitHub Actions |

## Starting and stopping

- **Claude reviewer.** It starts by itself when a pull request is opened, pushed to, or marked ready; a draft is not reviewed. "@claude" and a request from the owner, in a comment on a pull request, has Claude change that pull request; on an issue, Claude does the work on a branch of its own and opens a pull request. To stop it, turn the workflow off in the code repository's **Actions**.
- **Merge gate.** `systemctl --user stop gate-loop` stops it, and `systemd-run --user --unit gate-loop` with the path of `gate-loop.sh` starts it again. It leaves drafts alone, and any pull request whose number is in `SKIP` in `gate-loop.sh`. GitHub refuses a merge while a thread is open, and the gate tries again the next round.
- **Claude Console agents.** The owner starts each run in the Console, naming the area and the budget.
- **Kiro.** Each job is its own unit, stopped with `systemctl --user stop` and its name, such as `kiro-fix`.
- **Cursor bot.** A comment with "cursor-bot" starts one run. It ends when that one thing is done.
- **Cursor in the browser.** The owner starts each pass with one of the prompts.
- **Copilot.** It runs at 09:00 UTC each day, and by hand from the code repository's **Actions**, **wiki**, **Run workflow**. Without a token it says so and stops.

## How work moves

1. Findings come from the Console auditor, from Cursor's browser passes and from the persona reviews.
2. Each becomes an issue, with labels.
3. Kiro takes the `bug-hunter` and `audit` issues. For anything that should be done at once, the owner comments "cursor-bot".
4. The fix is a pull request.
5. The Claude reviewer reads it, and the merge gate merges it when it passes.
6. The live VM deploys it within minutes.
7. Copilot updates this site the next morning.

## Labels

| Label | What it marks |
|---|---|
| `bug-hunter` | filed by the Console auditor; Kiro fixes it |
| `audit` | found by a read-only audit pass; Kiro takes it |
| `full-surface` | found in a pass over every feature |
| `walkthrough`, `usability`, `slow` | found using the screens, as the names say |
| `decision` | a decision only the owner can make |
| `severity:high`, `severity:medium`, `severity:low` | how bad a finding is |

## Rules every agent follows

- Never merge. Only the merge gate merges.
- Never touch the access rules or `app/design/` without the owner's word.
- Never read secrets.
- Desktop only.
