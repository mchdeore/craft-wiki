# Quickview

Figures for `main` at `a7d508ef`, computed by `agent/quickview.py` on 2026-12-15 00:30 UTC. No figure here is written by a model.

## Lines of code

| Language | app/ | web/ (Solid) |
|---|---|---|
| CSS | 0 | 2624 |
| HTML | 0 | 28 |
| JavaScript | 0 | 23072 |
| JavaScript (JSX) | 0 | 26110 |
| Python | 34408 | 156 |
| SQL | 133 | 0 |
| Shell | 0 | 164 |
| **All** | 34541 | 52154 |

## Tests

- Back-end cases (`@case` in `app/tests`): 608
- React tests (`test(` and `it(` in `web/react`): 0

## Issues by label

| Label | Open | Closed |
|---|---|---|

## Last five merges

- `a7d508ef` 2026-12-14: License: holder is Marc Etienne Chedore (mchdeore) (#1246)
- `8ba9dde6` 2026-12-11: Owner-approved: Queue jobs by decorator, create objects from their class, and drop the old call forms (#1238)
- `037614e9` 2026-12-11: Owner-approved: Run the editor's calls through declared methods, and PowerPoint through the same Draft (#1218) (#1237)
- `b1afd41e` 2026-12-10: Finish object first: one Word path, Version references, and files that open without the editor (#1236)
- `8b6e2e4d` 2026-12-10: Declare methods on their file kinds (#1235)

## Last release

`release-2026-12-11-4`

## The React port

0 of 11 batch tickets (#851–#861) closed

## Agent spend this month

C$2,018.55 (US$1,399.05)

| Month | C$ | US$ |
|---|---|---|
| 2026-12 | C$2,018.55 | US$1,399.05 |, from the agent ledger.

## The agent's context

`context: ideals v4 · decisions 2026-12-11 · deps 8c98cf3 · pack 3885036`

Owner ideals: v4 (`.github/agent/ideals.md`). The last five owner decisions (`.github/agent/decisions.md`):

- 2026-12-10 [Process]: owner: "add a ticket to remove old paths and like completely switch over the object first and then we'll continue building so we don't work against ourselves". #1218 is built first and completely; no other ticket starts until it is done. This replaces the order in the two lines above that put Versions (#1180) first and #1218 last. A new way and an old way never stand side by side: the build that adds the new one deletes the old one. Nothing already saved is rewritten; older history is read by one module where it is loaded.
- 2026-12-10 [Architecture]: editing Word and Excel is the one exception to "no WebSocket needed": that editor runs on CRAFT's own address and needs one. With WebSockets blocked the file still opens to read and download, and the page says why it cannot be edited.
- 2026-12-11 [Architecture]: owner: "complete objects first and completely remove old refereces, make collabora port call our routes as well." The editor's calls keep the addresses and verbs its protocol fixes, and each one runs a declared method of the file (`editor_info`, `editor_file`, `save_office_draft`). `app/wopi.py` reads no object and keeps no change itself; a test holds it to that. PowerPoint leaves its in-memory path for the Draft, lease and Post that Word and Excel use, one writer at a time. That removal is the one exception to "PowerPoint work waits until after Dec 18".
- 2026-12-11 [Architecture]: owner: "use handling decorators everywhere too"; "decorators can also used to add jobs to queue and since it hits an interface we have all the information we need either directly or by user reference"; "mandate all of these things in documentation, instructions and tests, including object first where information is stored in an object tree structure or set of structures and interaction with them is though methods and creation is from the class". `@call` names the jobs a method may queue, the method returns a `Job`, and the pipeline queues it as the caller. `@step` declares a worker's step and `@handled` an HTTP request. Every kind has a class, and only its `create` makes a new object. AGENTS.md states the rules and `app/tests/test_object_versions.py` fails a change that breaks one.
- 2026-12-11 [Architecture]: owner: "complete objects first and completely remove old refereces". The app no longer runs calls kept in a form from before every call was an object method: a folder that holds them is refused unopened, and a library in a database is not affected. The four switches that replayed them are gone from the store. The short call forms the cases and the archived seed stories use are in `app/tests/calls.py`. Versions, links and corrections already saved in the earlier form stay readable until the owner approves converting them.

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

