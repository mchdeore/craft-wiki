## State of CRAFT

CRAFT is a working back end (`app/`), a SolidJS front end (`web/src/`) deployed to the live VM, and a React 19 + Mantine 8 port in progress (`web/react` on branch `port/react`). The Dec 18 executive demo runs on Solid `main`; the port is not deployed before then.

### What works

- **The library** (`app/store.py`): objects kept in memory, read and changed by eight calls. PostgreSQL persistence works (`app/pg.py`, `app/tables.py`, `app/library.sql`), used by the server (`app/server.py`) and worker (`app/worker.py`).
- **Documents and Office files**: text, Word, Excel and PowerPoint edited in the browser (Collabora); PDFs shown with text from `pypdf`; pictures uploaded, seen and captioned.
- **Tables**: SQL queries, column formulas (`app/equations.py`), type changes (`app/retype.py`).
- **Notebooks**: cells edited and run in isolated machines (one per job, no network).
- **Values** (formerly parameters): typed by hand or quoted from a part, listed on the document, usable in Playground formulas. "Make it a value…" on paragraphs, cells, rows, notebook outputs.
- **Quotes**: a copy of a part of any version, with a "Quoted from" header and "Quoted in" on the source.
- **Links on maps**: drawn between objects, typed, drawn on a space map (React Flow). Maps support drag, snap, grab and link handles, frozen nodes.
- **Spaces**: the one explorer, with filters (Whose, Tag, Owner, Changed), pins, colour, nested space tree in the rail. No Home page.
- **Changes**: one line per change, with apply, decline and undo; Sprout proposals appear there.
- **Search**: by words, by fields, by meaning (embedding model).
- **Sharing**: by person or role, levels of access (`read`/`organise`/`edit`/`approve`), no approval wait.
- **Sprout**: agent that reads what the asker may read, cites it, and proposes changes.
- **Playground**: values charted over time, formulas with units, notebook `@analysis` functions.
- **Sign-in**, **Inbox**, **History**, **squash**, **bin**. 
- **Demo seed**: Mission Kestrel with seven days of work, real data, parameters, conversations, notebooks.

### Tests and code size

- 350 back-end cases (`app/tests/`).
- 15 870 lines of Python in `app/`, 25 084 lines of JavaScript/JSX/CSS/HTML in `web/src/` (SolidJS).
- 0 React tests yet.

### The React port

0 of 11 batch tickets (#851–#861) are closed. The port follows criteria C1–C10 (#841–#850) covering visual foundation, component contracts, interaction, rights, values/quotes/maps, changes/history, spaces/rail, document views, accessibility. The last batch (#861) is parity proof, drift replay, full Playwright walk and axe scan, then cutover. The Dec 18 executive demo runs on Solid `main`; the port is not deployed before then.

### In progress or blocked

- **Open issues**: no open issues at this time (React port tickets #851–#861 and port-criteria items are tracked in their own pipeline).
- **Key items**: values and Playground improvements, search speed, rail and space list refinements – all on hold until after Dec 18.
- **Per-object PostgreSQL tables** and **PowerPoint work** wait until after Dec 18.
- **Staging and production** not yet set up; the live site runs `main` from the live VM's `CRAFT_BRANCH`.

### Known bugs (selection)

- #836: "Tell me about changes" writes a version, cluttering History.
- #833: Notebook note cells show raw Markdown.
- #832: Header stack leaves little room for the document.
- #827: Inbox badge counts every notice, but Inbox opens on an empty "For you".
- #826: Details shows raw server error on Inbox, Changes, Search, Playground.
- #825: Page hashes for Inbox, Changes, Search, Playground open a dead tab.
- #611: "Yesterday" names the day before yesterday after clocks go forward.
- #862: Undo after saving a notebook chart is refused (409).

### Agent bot

The bot runs on `fnhub` (two agent runners) and `fntophub` (one agent runner, merge gate, ledger, local-state workflows) with one review per non-draft pull request (critique only). The owner's commands (`/agent fix`, `/agent ship`, `/agent tix`, `/agent veto`, `/agent triage`, `/agent ideals`, `/agent cancel`, `/agent wiki`) are handled by separate roles (`.github/agent/roles/`). The bot never deploys, never touches production, and uses a shared spend cap of C$500/month (US$350.48). This month: C$132.58 (US$92.94) spent.

### Last release

`release-2026-12-03-4`
