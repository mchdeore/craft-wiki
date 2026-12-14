---
layout: default
---

# Development

How CRAFT is worked on: where it runs, how a change ships, what it is held to, and how to make the usual changes.

## Where it runs

- The live site runs on a cloud VM, with k3s.
- CI runs on the CI machine (runners labelled `ci` and `big`).
- The main machine keeps the merge gate, the spend ledger, the local-state workflows and one agent runner.
- Two more agent runners are on the CI machine. If the CI machine is down, CI waits and the main machine takes the `ci` label back until it returns.
- Nothing is built, checked or run on the owner's own computer. It is where the owner's sessions plan and look on.

## How a change ships

1. A pull request, for one change.
2. The agent's automated review (critique only): it reads every changed line for bugs and for simpler code, and leaves each finding as a thread. Only nits or nothing prompts the merge gate; otherwise an automatic `/agent fix` runs (at most 2 rounds). If that still leaves findings, the pull request is marked `agent-stuck` for the orchestrator.
3. The merge gate on the main machine: when all checks pass, the review has finished and every thread is resolved, it squash-merges the pull request onto the newest main.
4. The image: a merge to main runs the checks again and builds the image, kept under its commit.
5. The live VM: an auto-release timer runs `deploy/pull` every 3 minutes. It deploys the newest main once its image is built, and puts the one before back if it does not come up ([deploying](running.md#deploying)).

Only the gate merges. The owner may use `/agent ship` to fast-track a pull request: no review, only the checks on the main machine; when they pass, the bot squash-merges as the owner, closes the linked issue and deletes the branch. The auto-release timer still ships main — the bot never deploys. Who does what is on [agents and automation](agents.md).

## Ideals

- Fewest lines. The best change deletes code or reuses what exists. Solve each problem once.
- Plain words, in the code and on screen. A refusal says why, in words a person reads.
- Comments say why, never what.
- One library of objects, and the same few calls for everyone ([the calls](architecture.md#the-calls)). The screens, Sprout and the jobs have no other way in.
- The design files (`app/design/`) and the access rules change only on the owner's word. Such a commit starts with "Owner-approved:".
- Desktop only: no phone layouts.

## Strategy

- The executive demo is on 2026-12-18. Until then, small pull requests that are easy to undo.
- A broken main is the worst outcome: nothing merges that has not passed every check on top of the newest main.
- The Dec 18 demo runs on `main`, which is now React 19 + Mantine 8 (the SolidJS front end is gone after #887).
- The front end stack is final: React 19 + Vite, Mantine 8, AG Grid Community, React Flow, Tiptap and zustand.
- No ONLYOFFICE: Word, Excel and PowerPoint open in [the CRAFT editor](documents.md).
- PowerPoint work waits until after the demo.

## Set up

CRAFT is not open source: the code may not be used or changed without its owner's written permission. You need a clone of the repository, which only people given access can see.

`scripts/dev setup` fetches Python, what the checks need and the screens' packages, and says what is missing and where it is had. It installs nothing system-wide. [Running CRAFT](running.md#on-your-own-computer) says how to start it.

The map of the repository is in its `README.md`, and the map of the screens in `web/README.md`. Start with [architecture](architecture.md), then `app/store.py` and `app/design`.

The official documentation has these pages (also linked from [its contents page](README.md)):
| Page | What it holds |
|---|---|---|
| [Vision](vision.md) | The store, object and interface vision for CRAFT |
| [Design principles](design-principles.md) | The design system and principles |
| [Feature map](feature-map.md) | Every feature, who may use it, how to reach it and where it stands |
| [Glossary](glossary.md) | The glossary of terms used throughout |
| [Architecture](architecture.md) | The parts and how a change flows through them |
| [Decisions](decisions.md) | Design choices and owner decisions |
| [Dependencies](dependencies.md) | The tech stack and every dependency with its version |
| [Running](running.md) | How to run, seed and check |
| [Development](development.md) | How a change reaches main |
| [State](state.md) | What is done, in progress and blocked |
| [Roadmap](roadmap.md) | What comes next |
| [Agents](agents.md) | The agent system |

## Checks

| Command | What it checks |
|---|---|
| `scripts/check` | every case, with the library in memory |
| `scripts/check db` | the same cases with the library in PostgreSQL, in the test database whose address is in `CRAFT_TEST_DATABASE` |
| `scripts/dev test db` | the same, in a throwaway PostgreSQL it starts, which stays up until `scripts/dev reset` |
| `scripts/dev screens` | builds the screens, then draws each panel and view once |
| `python3 app/design/check.py` | the design files: every example replays, and what they declare holds |
| `cd web && npm run check` | builds the screens (Vite) and runs the unit checks (Vitest) |
| `cd web && bash tools/seeded-e2e.sh` | the seeded end-to-end checks (Playwright) |
| `machine/prove` | the launcher on this host, against hostile code; it needs `/dev/kvm` and the built image, and no other may run beside it |
| `scripts/speed` | how fast search, history and what a person does are in a large library, in the test database whose address is in `CRAFT_TEST_DATABASE`; `scripts/dev database` starts one and says it |

A word after the first two runs only the cases whose name holds it, or those of the file it names: `scripts/check equation`, `scripts/check app/tests/test_sql.py`. `scripts/check --list` lists them. They fail when a case fails, when none ran, and when a file of cases could not be read, and name at the end the cases that failed.

The merge gate and the workflow `checks` run `scripts/check`, `scripts/check db`, `app/design/check.py`, and `cd web && npm run check`. The seeded end-to-end checks are run separately when a change touches web files.

Cases are in `app/tests`, by topic. A case is a function under the sentence it asserts. It makes every object it needs, so it runs alone, in any order and beside others: on Linux several run at once, so no two may use one port or one file. It goes above the last line of its file, which runs the cases that are there by then. No case asks a hosted model. The program inside a machine is run in the test's own process; one case does the same in real machines, says so, and is skipped where the host has none.

## Make a change

1. Make a branch from main, for one change.
2. Change the code. Keep it short, in plain words, like the code around it. Remove before adding.
3. Add a case when there is behaviour to hold. Give it a name that says what is true.
4. Run the checks for the paths you changed (see the table in `AGENTS.md`): for `app/` run `scripts/check` and `scripts/check db`; for `app/design/` also `python3 app/design/check.py`; for `web/` run `npm run check` and then the seeded end-to-end checks.
5. Open a pull request. The agent reviews it (critique only) and either labels it `agent-approved` (only nits or nothing, and the gate merges) or starts an automatic `/agent fix` (at most 2 rounds). The owner may also use `/agent fix <direction>` or `/agent ship`. The merge gate merges it ([how a change ships](#how-a-change-ships)). After a change to `machine/` or to what reads a file (`readers.py`, `office.py`, `keys.py` and `values.py` in `app/`), put the fingerprint the machine workflow says in `machine/print`, or the host goes on with the machine it has.

Some rules hold everywhere:

- A new feature is a new kind, a field of a kind, or a use of the calls. It is not a new table, service or side store.
- The library decides. A screen asks, and shows a refusal in its own words.
- Python a person wrote runs in a [machine](machines.md), and what a person uploaded is read in one.
- Never log a key, password, token, prompt, answer or document text.
- The design files and what the store allows change only when the owner agrees first.

## Add a kind

Ask the owner first: a kind is a design file.

1. Write `app/design/content.<name>.json`. Start from the shortest, `app/design/content.skill.json`. `declares` says what the content may hold, what is read into `about`, which maps are in an order, what text it exposes, which file endings it takes (`accepts`), its named edits (`recipes`) and what is checked. `app/design/envelope.json` says what each of those means.
2. Give it an example: a row, the changes that make it and their jobs. The store and the checker find the file by its name.
3. Run `python3 app/design/check.py` and the cases. Each kind's example is replayed through the store.
4. If it is a file people upload, its reader goes in `app/readers.py`, which runs in a machine and which neither the server nor the worker loads, and its writer, with what one holds until its first file is read (`start`), in `app/files.py`. Declare `upload` and its check, as the other files do. The machine is then built again. Add its endings (`ENDS`) and what its ids start with (`PREFIX`) to `web/src/library/files.js`, and the endings to `accepts`.
5. Give it a view. If people make one from the screens, add it to `create` in `web/src/library/objects.js`, to `NEW` (the **+ New** menu) in `web/src/actions.js`, and to `KINDS` (its name on screen) in `web/src/views/parts.jsx`. If a notebook may be handed one, add it to `KINDS` in `web/src/views/Notebook.jsx`.

## Add a view or a panel

A view shows one kind. Write `web/src/views/<Name>.jsx`, name it under its kind in `web/src/views/index.js`, and add an object of that kind, with words the view shows, to `web/check.mjs`. The check fails without it. Start from `web/src/views/Skill.jsx`.

A panel is a file in `web/src/panels/`, shown in the dock (`web/src/frame/Dock.jsx`) or as a page of the frame (`web/src/frame/go.js`), and named in `PANELS` in `web/check.mjs` or in a file of `web/check/`. How a screen reads and changes objects is in `web/README.md`.

## Add a job

Ask the owner first: a job's name is in the design files.

1. Write its step, a function in a file of its own, such as `app/retype.py`, which needs no machine, or `app/importing.py`, which does. It starts the job, makes its asker's own calls, and ends the job.
2. Put its name in the `purpose` of `app/design/run.job.json`. The names the store takes are read out of the brackets in that sentence. Name it too where `app/design/tables.json` and `app/design/envelope.json` list them. Anyone who may read the object may ask for it, unless a check of its kind names the job or `_may_run` in `app/store.py` says it takes edit.
3. Name it in `OPS` in `app/worker.py`, in `WAITS` if it waits for a machine or a model, and in `REPEAT` if it is safe to repeat.
4. Add it to a worker's command: in `deploy/craft.yaml`, or in `deploy/machines.yaml` if it needs a machine, and in `scripts/dev`. A job no worker is told to take stays queued.
5. If it runs a person's code, say what it is handed in `handed` in `app/runs.py`, what the machine does in `KINDS` in `machine/runner.py`, and what a failure is called in `CALL` in `app/machine.py`. The machine is then built again.
6. Say what it does in plain words in `DID` in `web/src/panels/Inbox.jsx`, and in `RAN` in `web/src/library/notices.js`. How a button asks for a job and follows it is in `web/README.md`.
7. Add a case, and a row to the [table of jobs](architecture.md#workers-and-the-queue).

## Workflows

| Workflow | When | What it does |
|---|---|---|
| `checks` | each pull request, and main | the checks of the merge gate |
| `agent` | each pull request (on open or push), and on the owner's `/agent` commands | automated review (critique only; either labels `agent-approved` or starts automatic `/agent fix`), `/agent fix`, `/agent ship`, `/agent tix`, `/agent triage`, `/agent wiki`, `/agent veto`, `/agent ideals` and the other commands; see [agents](agents.md) |
| `agent-watch` | every 5 minutes | re-queues stuck agent items |
| `agent-health` | daily | checks the agent system is working |
| `image` | a merge to main | runs the checks in memory and on PostgreSQL, builds `craft` and keeps it under its commit |
| `machine` | a merge that changes the machine, what reads a file or the workflow, each month, and by hand | builds `craft-machine` and keeps it under its fingerprint |
| `deps` | each pull request | checks that `.github/agent/deps.md` matches the manifests |
| `wiki` | after every fifth merge to main, and by hand | rewrites this site from what `main` changed; see [agents](agents.md) |
| `agent-context` | when a change touches the agent's rules | re-checks the context pack |

No workflow deploys, and this site needs none ([how it is published](EDITING.md#how-it-is-published)). The host that runs CRAFT fetches what was built, or builds it from the commit ([deploying](running.md#deploying)).

## Pages from the design library

The official documentation now includes pages generated from the design library (see [Vision](vision.md), [Design principles](design-principles.md), [Feature map](feature-map.md), [Glossary](glossary.md) and others linked from [README](README.md)). These pages are updated automatically by the wiki workflow and cover the store vision, the design system, the full feature map, the project glossary and more.
