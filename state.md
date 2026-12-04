## State of CRAFT

CRAFT is a working back end (`app/`) and a React 19 + Mantine 8 front end (`web/src/`) on `main`. The SolidJS front end has been replaced (#887) — the Dec 18 executive demo runs on `main`, which is React.

### What works

- **The library** (`app/store.py`): objects kept in memory, read and changed by eight calls. PostgreSQL persistence works (`app/pg.py`, `app/tables.py`, `app/library.sql`), used by the server (`app/server.py`) and worker (`app/worker.py`).
- **Documents and Office files**: text, Word, Excel and PowerPoint edited in the browser (Collabora); PDFs shown with text from `pypdf`; pictures uploaded, seen and captioned.
- **Tables**: SQL queries, column formulas (`app/equations.py`), type changes (`app/retype.py`).
- **Notebooks**: cells edited and run in isolated machines (one per job, no network). Jupyter notebooks (`.ipynb`) are the only runnable files (#949); other code files (`.py`, `.sql`, `.r` and so on) open read-only in the numbered plain editor with no Run (#949). Outputs are temporary and vanish when the kernel restarts or the notebook closes — to keep something, write to the home drive (`craft.home`) and use Home's "Add to space" (#949).
- **Values** (the word in the UI — "parameter" survives only in older code): typed by hand or quoted from a part, listed on the document, usable in Playground formulas. "Make it a value…" on paragraphs, cells, rows, notebook outputs. The two words are one feature; triage merges "parameter" and "value" tickets together.
- **Quotes**: a copy of a part of any version, with a "Quoted from" header and "Quoted in" on the source.
- **Links on maps**: drawn between objects, typed, drawn on a space map (React Flow). Maps support drag, snap, grab and link handles, frozen nodes.
- **Spaces**: the one explorer, with filters (Whose, Tag, Owner, Changed), pins, colour, nested space tree in the rail. No Home page.
- **Changes**: one line per change, with apply, decline and undo; Sprout proposals appear there.
- **Search**: by words, by fields, by meaning (embedding model).
- **Sharing**: by person or role, levels of access (`read`/`organise`/`edit`/`approve`), no approval wait.
- **Sprout**: agent that reads what the asker may read, cites it, and proposes changes.
- **Playground**: values charted over time, formulas with units, notebook `@analysis` functions.
- **Sign-in**, **Inbox**, **History**, **squash**, **bin**.
- **Demo seed**: Mission Kestrel with seven days of work, real data, values, conversations, notebooks.

### Tests and code size

- 384 back-end cases (`app/tests/`, `@case`).
- 16 765 lines of Python in `app/`, 27 824 lines of JavaScript/JSX/CSS/HTML in `web/` (the React front end is now in `web/src`).
- 0 React tests yet.

### The React port

The React port is merged (#887): `web/src` is React 19 + Mantine 8 on `main`. No batch tickets (#851–#861) remain. The Solid front end is gone. The Dec 18 demo runs on `main`, which is React.

### In progress or blocked

- **Key items**: values and Playground improvements, search speed, rail and space list refinements — all deferred until after Dec 18.
- **Per-object PostgreSQL tables** and **PowerPoint work** wait until after Dec 18.
- **Staging and production** not yet set up; the live site runs `main` from the live VM's `CRAFT_BRANCH`.

### Known bugs

See open issues on the repository for the full list. Current bugs include #836, #833, #832, #827, #826, #825, #611, and #862.

### Agent bot

The bot runs on `fnhub` (two agent runners, CI) and `fntophub` (one agent runner, merge gate, ledger, local-state workflows) with one review per non-draft pull request (critique only). The owner's commands (`/agent fix`, `/agent ship`, `/agent tix`, `/agent veto`, `/agent triage`, `/agent ideals`, `/agent cancel`, `/agent wiki`) are handled by separate roles (`.github/agent/roles/`). The bot never deploys, never touches production, and uses a shared spend cap of C$500 (US$350.48 in the ledger). This month (2026-12): C$483.21 (US$338.71) spent.

### Last release

`release-2026-12-04-6`
