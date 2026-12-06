# Quickview

Figures for `main` at `87333a5c`, computed by `agent/quickview.py` on 2026-12-06 11:59 UTC. No figure here is written by a model.

## Lines of code

| Language | app/ | web/ (Solid) |
|---|---|---|
| CSS | 0 | 2461 |
| HTML | 0 | 28 |
| JavaScript | 0 | 18543 |
| JavaScript (JSX) | 0 | 23963 |
| Python | 25328 | 156 |
| SQL | 115 | 0 |
| Shell | 0 | 150 |
| **All** | 25443 | 45301 |

## Tests

- Back-end cases (`@case` in `app/tests`): 494
- React tests (`test(` and `it(` in `web/react`): 0

## Issues by label

| Label | Open | Closed |
|---|---|---|

## Last five merges

- `87333a5c` 2026-12-06: Wiki refresh: regenerate Glossary from the code glossary (#1167)
- `f9cdec14` 2026-12-06: Keep recent views open and bound client object reads (#1166)
- `53f6f5c8` 2026-12-06: Owner-approved: Autosave shared edits privately and publish them as history (#1129) (#1165)
- `9acb0589` 2026-12-06: Builder: write a Lines: justification when the line budget needs one (#1164)
- `6d9b0e66` 2026-12-06: Apply #1159's walls: glossary rule, budgets, full history for the code budget (#1162)

## Last release

`release-2026-12-06-13`

## The React port

0 of 11 batch tickets (#851–#861) closed

## Agent spend this month

C$1,279.03 (US$899.90)

| Month | C$ | US$ |
|---|---|---|
| 2026-12 | C$1,279.03 | US$899.90 |, from the agent ledger.

## The agent's context

`context: ideals v4 · decisions 2026-12-06 · deps 8c98cf3 · pack 0db9d66`

Owner ideals: v4 (`.github/agent/ideals.md`). The last five owner decisions (`.github/agent/decisions.md`):

- 2026-12-05 [Access]: a "comment" share level sits between read and edit (owner: "push review … the user that owns the document gets a notification"). Someone with it can push to a Word, Excel or PowerPoint file only with Reviewing on: the push must carry tracked changes or comments, and change no existing text outside them. `_allow()` checks it, like the other levels. It is offered in Share beside view and edit, and opens the editor in Reviewing, locked.
- 2026-12-06 [Data]: per-object PostgreSQL tables start now (owner, Dec 6), behind the `REAL_TABLES` flag, off by default and never on the live site before Dec 18. The plan's section 5 decisions take its recommendations (#508).
- 2026-12-06 [Access]: owner request 14 (#1119): demo people and demo files are kept apart by the store. This decision authorises the access-rule changes #1119 scopes: a `test` account marker and `meta.demo` on top-level spaces (added to `app/design/envelope.json`), checked in `_can`, `_allow`, `found_by`, Postgres listing and search, the share picker, people lists and Inbox. Real people never see demo content; a demo person sees only demo content; the `admin` role (the owner on live) sees both, with a grey Demo state. Cross-boundary share, copy and move are refused. It lands as one `Owner-approved:` commit listing each rule as was → now (hard rule 7).
- 2026-12-06 [UI]: `docs/design/` (#1122, #1149) is the design library and the source for goals, workflows W1 to W11, standards, view status and tracking; it supersedes `.github/agent/ui/` where they disagree, and that folder keeps only the Dec 4 remake's exact measurements and labels. A pull request that changes a view updates its `docs/design/views/` page.
- 2026-12-06 [Access and design]: an open ticket labelled `owner-request` that scopes a change to `app/design/` or to the access rules (`_can`, `_allow`, `found_by`, `LEVELS`) is the owner decision hard rule 7 asks for: its "Owner's words" authorise exactly what its Scope lists, no more. It lands as one `Owner-approved:` commit that cites the ticket and lists each changed rule or kind as was → now. This covers the Dec 6 chain (#1126 SQL function kind and the `sql` job op, #1111, #1115, #1129, #1128, #1130, #1133, #1139). Anything outside a ticket's Scope still needs its own line here.

## Dependencies and their docs

From `.github/agent/deps.md` (written by `agent/deps-docs.py`).

### npm: web/package.json

| Package | Version | Docs |
|---|---|---|
| `@axe-core/playwright` | `4.14.1` | [github.com](https://github.com/dequelabs/axe-core/blob/v4.14.1/doc/API.md) |
| `@codemirror/autocomplete` | `6.20.4` | [www.npmjs.com](https://www.npmjs.com/package/@codemirror/autocomplete/v/6.20.4) |
| `@codemirror/commands` | `6.11.2` | [www.npmjs.com](https://www.npmjs.com/package/@codemirror/commands/v/6.11.2) |
| `@codemirror/lang-markdown` | `6.5.3` | [www.npmjs.com](https://www.npmjs.com/package/@codemirror/lang-markdown/v/6.5.3) |
| `@codemirror/lang-python` | `6.2.1` | [github.com](https://github.com/codemirror/lang-python#readme) |
| `@codemirror/lang-sql` | `6.10.0` | [github.com](https://github.com/codemirror/lang-sql#readme) |
| `@codemirror/language` | `6.13.1` | [www.npmjs.com](https://www.npmjs.com/package/@codemirror/language/v/6.13.1) |
| `@codemirror/search` | `6.7.3` | [www.npmjs.com](https://www.npmjs.com/package/@codemirror/search/v/6.7.3) |
| `@codemirror/state` | `6.7.6` | [www.npmjs.com](https://www.npmjs.com/package/@codemirror/state/v/6.7.6) |
| `@codemirror/view` | `6.44.2` | [www.npmjs.com](https://www.npmjs.com/package/@codemirror/view/v/6.44.2) |
| `@fontsource-variable/hanken-grotesk` | `5.3.0` | [fontsource.org](https://fontsource.org/fonts/hanken-grotesk) |
| `@fontsource-variable/jetbrains-mono` | `5.3.0` | [fontsource.org](https://fontsource.org/fonts/jetbrains-mono) |
| `@lezer/highlight` | `1.2.5` | [www.npmjs.com](https://www.npmjs.com/package/@lezer/highlight/v/1.2.5) |
| `@mantine/charts` | `8.3.18` | [v8.mantine.dev/llms.txt](https://v8.mantine.dev/llms.txt) |
| `@mantine/core` | `8.3.18` | [v8.mantine.dev/llms.txt](https://v8.mantine.dev/llms.txt) |
| `@mantine/dates` | `8.3.18` | [v8.mantine.dev/llms.txt](https://v8.mantine.dev/llms.txt) |
| `@mantine/form` | `8.3.18` | [v8.mantine.dev/llms.txt](https://v8.mantine.dev/llms.txt) |
| `@mantine/hooks` | `8.3.18` | [v8.mantine.dev/llms.txt](https://v8.mantine.dev/llms.txt) |
| `@mantine/modals` | `8.3.18` | [v8.mantine.dev/llms.txt](https://v8.mantine.dev/llms.txt) |
| `@mantine/notifications` | `8.3.18` | [v8.mantine.dev/llms.txt](https://v8.mantine.dev/llms.txt) |
| `@mantine/spotlight` | `8.3.18` | [v8.mantine.dev/llms.txt](https://v8.mantine.dev/llms.txt) |
| `@mantine/tiptap` | `8.3.18` | [v8.mantine.dev/llms.txt](https://v8.mantine.dev/llms.txt) |
| `@playwright/test` | `1.65.2` | [playwright.dev](https://playwright.dev/docs/intro) [playwright.dev](https://playwright.dev/docs/api/class-playwright) |
| `@replit/codemirror-indentation-markers` | `6.5.3` | [github.com](https://github.com/replit/codemirror-indentation-markers#readme) |
| `@testing-library/react` | `16.3.3` | [github.com](https://github.com/testing-library/react-testing-library#readme) |
| `@testing-library/user-event` | `14.6.14` | [github.com](https://github.com/testing-library/user-event#readme) |
| `@tiptap/extension-image` | `3.35.1` | [tiptap.dev/llms.txt](https://tiptap.dev/llms.txt) [tiptap.dev](https://tiptap.dev/docs/editor/getting-started/overview) |
| `@tiptap/markdown` | `3.35.1` | [tiptap.dev/llms.txt](https://tiptap.dev/llms.txt) [tiptap.dev](https://tiptap.dev/docs/editor/getting-started/overview) |
| `@tiptap/pm` | `3.35.1` | [tiptap.dev/llms.txt](https://tiptap.dev/llms.txt) [tiptap.dev](https://tiptap.dev/docs/editor/getting-started/overview) |
| `@tiptap/react` | `3.35.1` | [tiptap.dev/llms.txt](https://tiptap.dev/llms.txt) [tiptap.dev](https://tiptap.dev/docs/editor/getting-started/overview) |
| `@tiptap/starter-kit` | `3.35.1` | [tiptap.dev/llms.txt](https://tiptap.dev/llms.txt) [tiptap.dev](https://tiptap.dev/docs/editor/getting-started/overview) |
| `@tiptap/static-renderer` | `3.35.1` | [tiptap.dev/llms.txt](https://tiptap.dev/llms.txt) [tiptap.dev](https://tiptap.dev/docs/editor/getting-started/overview) |
| `@vitejs/plugin-react` | `6.3.1` | [github.com](https://github.com/vitejs/vite-plugin-react/tree/main/packages/plugin-react#readme) |
| `@xyflow/react` | `13.0.3` | [reactflow.dev/llms.txt](https://reactflow.dev/llms.txt) [reactflow.dev](https://reactflow.dev/api-reference) |
| `ag-grid-community` | `36.3.0` | [www.ag-grid.com](https://www.ag-grid.com/archive/36.3.0/react-data-grid/) [www.ag-grid.com/llms.txt](https://www.ag-grid.com/llms.txt) |
| `ag-grid-react` | `36.3.0` | [www.ag-grid.com](https://www.ag-grid.com/archive/36.3.0/react-data-grid/) [www.ag-grid.com/llms.txt](https://www.ag-grid.com/llms.txt) |
| `dayjs` | `1.11.19` | [day.js.org](https://day.js.org) |
| `jsdom` | `31.0.1` | [github.com](https://github.com/jsdom/jsdom#readme) |
| `react` | `19.3.1` | [react.dev/llms.txt](https://react.dev/llms.txt) |
| `react-dom` | `19.3.1` | [react.dev/llms.txt](https://react.dev/llms.txt) |
| `recharts` | `3.11.3` | [github.com](https://github.com/recharts/recharts) |
| `vite` | `8.4.1` | [vite.dev/llms.txt](https://vite.dev/llms.txt) |
| `vitest` | `5.1.2` | [vitest.dev/llms.txt](https://vitest.dev/llms.txt) [vitest.dev](https://vitest.dev/api/) |
| `zustand` | `5.1.0` | [zustand.docs.pmnd.rs/llms.txt](https://zustand.docs.pmnd.rs/llms.txt) |

### PyPI: machine/pyproject.toml

| Package | Version | Docs |
|---|---|---|
| `docxtpl` | `0.20.2` | [github.com](https://github.com/elapouya/python-docx-template) |
| `duckdb` | `2.0.0` | [duckdb.org](https://duckdb.org/docs/stable/clients/python/overview) |
| `matplotlib` | `3.11.2` | [matplotlib.org](https://matplotlib.org) |
| `numpy` | `2.5.5` | [numpy.org](https://numpy.org/doc/) |
| `openpyxl` | `3.1.5` | [openpyxl.readthedocs.io](https://openpyxl.readthedocs.io/en/stable/) |
| `pandas` | `3.1.1` | [pandas.pydata.org](https://pandas.pydata.org/docs/) |
| `pint` | `0.26.2` | [pint.readthedocs.io](https://pint.readthedocs.io/) |
| `pyarrow` | `26.0.1` | [arrow.apache.org](https://arrow.apache.org/docs/python) |
| `pypdf` | `7.1.0` | [pypdf.readthedocs.io](https://pypdf.readthedocs.io/en/latest/) |
| `python-docx` | `1.2.0` | [python-docx.readthedocs.org](https://python-docx.readthedocs.org/en/latest/) |
| `python-pptx` | `1.0.2` | [python-pptx.readthedocs.io](https://python-pptx.readthedocs.io/en/latest/) |
| `scikit-learn` | `1.9.1` | [pypi.org](https://pypi.org/project/scikit-learn/#files) |
| `scipy` | `1.18.1` | [docs.scipy.org](https://docs.scipy.org/doc/scipy/) |
| `statsmodels` | `0.15.0` | [www.statsmodels.org](https://www.statsmodels.org/stable/index.html) |
| `sympy` | `1.14.0` | [sympy.org](https://sympy.org) |
| `vl-convert-python` | `1.9.0.post1` | [github.com](https://github.com/jonmmease/vl-convert) |

### Platform

| Part | Version | Docs |
|---|---|---|
| `Python (the server stack: standard library HTTP server, sqlite3, threading)` | `3.12.13` | [docs.python.org](https://docs.python.org/3.12/) |
| `psycopg 3 (the server's PostgreSQL driver; installed unpinned by the Dockerfile)` | `3, unpinned (the newest at each image build)` | [www.psycopg.org](https://www.psycopg.org/psycopg3/docs/) |
| `PostgreSQL with pgvector` | `0.8.7-pg18` | [www.postgresql.org](https://www.postgresql.org/docs/18/) [github.com](https://github.com/pgvector/pgvector/blob/v0.8.7/README.md) |
| `Collabora Online (the CRAFT editor for Office files) and WOPI` | `26.04.6.1.1` | [sdk.collaboraonline.com](https://sdk.collaboraonline.com/docs/) [learn.microsoft.com](https://learn.microsoft.com/en-us/microsoft-365/cloud-storage-partner-program/rest/) |

### Images

| Image | Tag | Docs |
|---|---|---|
| `node (Dockerfile)` | `22-alpine` | [hub.docker.com](https://hub.docker.com/_/node) |
| `python (Dockerfile)` | `3.12-alpine` | [hub.docker.com](https://hub.docker.com/_/python) |
| `debian (machine/Dockerfile)` | `trixie-20261104-slim` | [hub.docker.com](https://hub.docker.com/_/debian) |

