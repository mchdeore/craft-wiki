# Design decisions

## Product decisions

- **Office files**: Word, Excel and PowerPoint open only in the CRAFT editor (Collabora); there is no Quick view. Collabora stays the pinned upstream image. Its welcome page is the one reworded file ("Welcome to the CRAFT document/spreadsheet/presentation editor", with a "Built on Collabora Online" credit); nothing else in it is changed. (2026-11-30)
- **One upload is one version**: an editor save that changes nothing makes no version. (2026-11-30)
- **No separate Parameters page**: parameters are found by search and shown and edited in the document itself; edits are a draft and one Save makes one version. (2026-11-30)
- **No person-named Skills section**: the skills folder sits among the spaces, shared skills in Shared with me, and "/" in Chat. (2026-11-30)
- **Plain wording**: the Jobs board and the Details panel use plain words. (2026-11-30)
- **PDF text**: from pypdf. No OCR; scanned PDFs have no searchable text. (2026-11-30)
- **Desktop only**: never build, keep or walk a phone layout. (2026-11-30)
- **No approval wait**: a change within the poster's rights applies at once; one beyond them is refused. `Store.approval_waits` (off) restores the old behaviour. (2026-12-03, #816)
- **"needs approval" per space** stays an open decision (#803); it is not built. (2026-12-03)
- **Readers**: get a read-only view with a visible "Read only." line; new versions arrive live. In the Playground they use values but save nothing new. (2026-12-03)
- **Kept as designed**: the rail's Spaces tree (navigation), the wording "Quoted from" for values, and "Make it a value…" per output in notebooks. (2026-12-03)
- **Spaces is the one explorer**: with filters, pins and colour; there is no Home. (2026-12-03)
- **One home each for Share and History**: no greyed controls; a reader sees fewer controls, not disabled ones. (2026-12-03)

## Front end and stack decisions

- **CRAFT editor stays**: Collabora is used only for Office files (Word, Excel, PowerPoint). (2026-11-30)
- **Front end ported from SolidJS to React**: the stack is final: React 19 + Vite, Mantine 8, AG Grid Community (own paste handler, no Enterprise), React Flow for maps, Tiptap for CRAFT text documents and notebook notes, zustand for client state, and Collabora unchanged for Office files. This replaces the Blueprint plan and Kobalte (#835). No other library without the owner (#841). (2026-12-03)
- **#887 merged**: `web/src` is React 19 + Mantine 8 on `main`, and the Solid front end is gone. The Dec 18 demo runs on `main`, which is React. This supersedes the earlier lines that put the demo on Solid `main` and the port on `port/react`. (2026-12-04)
- **Every build critiques its own code** before its pull request. (2026-12-03)

## Process decisions

- **A batch the owner asks for**: one branch and one pull request, squash-merged by the owner, then shipped. (2026-12-03)
- **Model spend**: for the port and the bot shares one cap. Initially $140 (2026-12-03), later raised to $500 (2026-12-03), then changed to C$500 in all (AGENT_CAP=350.48 US$, at 1.4266 USD→CAD on Dec 4). The React port's earlier runs (US$88.04) carry over. (2026-12-04)
- **Every GitHub agent**: uses the owner's Azure models (AGENT_MODEL, AGENT_REVIEW_MODEL, AGENT_WIKI_MODEL); no other paid key or GitHub Models. (2026-12-03)
- **Bot never deploys or ships**: never touches production, the gate database or the k8s craft namespaces. (2026-12-03)
- **Pull request review loop**: the automatic review only critiques: gpt-5.4 (AGENT_REVIEW_MODEL) reviews every non-draft pull request when it is opened or pushed, with one review comment per finding and the summary comment. Only nits or nothing: `agent-approved`, and the merge gate merges. Otherwise `needs-owner`, the owner assigned and his review requested, and it stops: no automatic fix rounds. No Discord messages. (2026-12-03, updated 2026-12-04)
- **`/agent fix <direction>`**: the only way the bot fixes a pull request: AGENT_MODEL, about US$3 a run. The owner's direction wins over the findings; every open thread it does not exclude is fixed with a test or refuted, replied to and resolved; the checks run on the runner; the push starts a fresh review. (2026-12-03)
- **`/agent ship`**: the owner's "yes, send this out": no review; every check on the runner; a failing check fixed by AGENT_MODEL (only what fails, never a weakened test; at most 3 rounds, about US$4); then a squash merge as the owner (branch rules still apply), the branch deleted, the linked issue closed and open threads resolved ("shipped by owner"). On an issue it builds the ticket first. When the checks still fail, one short comment and `ship-failed`. The bot still never deploys: the auto-release timer ships main. (2026-12-03)
- **`/agent veto <comments>`**: remakes an issue or pull request to the owner's comments and logs the veto in decisions.md. (2026-12-03)
- **`/agent triage`**: works from a comment on any issue or pull request, open or closed, and from the Actions Run workflow button (also `wiki`); its summary goes on that item; no tracking issue is opened. Runs by itself every Monday. A veto makes at most five child tickets. (2026-12-04)
- **Bot comments on an issue only when the owner runs a command** (`/agent veto`, `/agent tix`, `/agent triage`); the ticket check on every new issue is dropped and runs only inside `/agent tix`. `/agent tickets` is renamed `/agent triage`. (2026-12-03)
- **Standalone tickets**: goal, context, scope and files, acceptance criteria, out of scope; `.github/ISSUE_TEMPLATE/ticket.yml`. `/agent tix` builds only a ticket that passes the check; one that does not is labelled `needs-detail`. (2026-12-03)
- **Wiki**: rewritten in full after every fifth merge, with a Quickview page whose figures a script computes. (2026-12-03)
- **Owner ideals**: carry stable IDs (I1…) and a version; findings cite an ideal (I…) or a criterion (C…). decisions.md is an append-only, dated log. (2026-12-03)
- **Before using a library API**: an agent reads the docs for the pinned version listed in `.github/agent/deps.md` (`agent/deps-docs.py`), not its memory. (2026-12-03)
- **Per-object PostgreSQL tables**: wait until after Dec 18. (2026-12-03)
- **PowerPoint work**: waits until after Dec 18. (2026-12-03)
- **The bot runs unattended**: rate limits are waited out and runs resumed, a missing deployment falls back (`*_FALLBACK` variables), a refused key or token stops with one alert on the alerts issue, the context pack is checked per job with a last good copy, reruns go on from the state in the summary comment, stuck items are re-queued once, `/agent cancel` stops a job, the spend warns at 80% and refuses at 100%, a daily health check runs, and the command-line agents are pinned (`agent/versions.env`). What each alert means: `.github/agent/RUNBOOK.md`. (2026-12-03, updated 2026-12-04)
- **All CI runs on fnhub** (runners labelled `ci`, `big`); fntophub keeps the merge gate, the ledger, the local-state workflows and one agent runner, and fnhub has two, so agent jobs run on both. If fnhub is down, fntophub takes the `ci` label back until it returns. (2026-12-03)
- **Builds and fixes never stop to ask**: where a ticket is unclear, the agent picks the best option within the ideals and decisions (simpler and lower demo risk on a tie), builds it, and lists each choice in a "Decisions I made" table; one `/agent fix` reverses any. Only a hard rule (secrets, production, forbidden paths, the cap) stops a build. (2026-12-04)
- **Fewer tickets and pull requests, more storyline**: every bot comment leads with a line of tags and a TL;DR of at most 40 words, with plans and details folded at the bottom; each action adds one short line to the item's history. `agent/watch.py tidy` (every 30 minutes and on every closed pull request, no model) keeps status true. (2026-12-04)
- **GitHub only, no Discord**: every agent action leaves a short comment in the item's history. Alerts with no item go on one alerts issue (`vars.AGENT_ALERTS_ISSUE`). Every issue and pull request the bot makes gets a milestone. (2026-12-04)
- **Ledger reservations**: before its model call each run reserves its limit in the shared ledger, so of runs starting together near the cap at most one passes; a reservation ends at the run's next row or release, or after 270 minutes. A runner off fntophub reads the ledger over ssh. (2026-12-04)
- **The `agent:ready` label is retired**. (2026-12-04)
- **Bot's prompt carries the full criteria** only for a change to `web/` or `app/` (and the wiki), an index otherwise; a model never commits: the runner commits with its title. (2026-12-04)
- **Light jobs** (`agent-watch`, `deps`, `agent-context`, the health report) run on fnhub; main's checks and image build only main's newest commit. (2026-12-04)
