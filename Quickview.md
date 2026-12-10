# Quickview

Figures for `main` at `9b2a84bf`, computed by `agent/quickview.py` on 2026-12-10 07:19 UTC. No figure here is written by a model.

## Lines of code

| Language | app/ | web/ (Solid) |
|---|---|---|
| CSS | 0 | 2601 |
| HTML | 0 | 28 |
| JavaScript | 0 | 21462 |
| JavaScript (JSX) | 0 | 25639 |
| Python | 30635 | 156 |
| SQL | 131 | 0 |
| Shell | 0 | 164 |
| **All** | 30766 | 50050 |

## Tests

- Back-end cases (`@case` in `app/tests`): 555
- React tests (`test(` and `it(` in `web/react`): 0

## Issues by label

| Label | Open | Closed |
|---|---|---|

## Last five merges

- `9b2a84bf` 2026-12-10: Owner-approved: Compare saved Versions and preserve their source links (#1224)
- `dbdf3755` 2026-12-10: Owner-approved: Save one fixed Version per object Post (#1180) (#1222)
- `85853b7e` 2026-12-10: Bot: a build that stops early with money left is sent back for the next items (#1223)
- `4701f403` 2026-12-10: Queue: a merge starts its ticket's next build at once (#1214)
- `b7d252a9` 2026-12-09: Tickets: the front end runs anywhere and is never blocked, proven by one check (#1221)

## Last release

`release-2026-12-10-8`

## The React port

0 of 11 batch tickets (#851–#861) closed

## Agent spend this month

C$1,528.93 (US$1,070.08)

| Month | C$ | US$ |
|---|---|---|
| 2026-12 | C$1,528.93 | US$1,070.08 |, from the agent ledger.

## The agent's context

`context: ideals v4 · decisions 2026-12-10 · deps 8c98cf3 · pack b9a13d2`

Owner ideals: v4 (`.github/agent/ideals.md`). The last five owner decisions (`.github/agent/decisions.md`):

- 2026-12-10 [Words]: the Versions words are Post, Draft, Get latest, Restore and True from. Never Push, Commit, Rollback, "valid from" or "effective" in the UI, tickets or docs; `web/src/ui/glossary.js` gets them as #1180 lands them.
- 2026-12-10 [Process]: owner: "Prioritize for biggest user experience impact". Within a ticket, the items people see and do every day are built first, each whole from its store to its screen. Across tickets the Lanes order of #1205 stands: Versions (#1180) first, and the others wait for it.
- 2026-12-10 [Architecture]: owner: "everything should be rewritten object fist at some point and tickets after it should have object first". #1218 moves every remaining call; every ticket written from now carries the acceptance item "Object first: every call this ticket adds or changes is a decorated method on its object's class, reached by a form POST…" (`roles/ticket-writer.md`).
- 2026-12-10 [Process]: owner: C$500 (US$350) more from 04:30 UTC Dec 10, so `AGENT_CAP` is 1397. "Don't ask me any more questions", "Only message me when full budget is spent and dont stop working": the orchestrator session decides within these lines, fixes and admin-merges what stops the bot, and reports once, when the cap is reached and everything built has merged (RUNBOOK, "The orchestrator session").
- 2026-12-10 [Process]: owner, on items only a person at a Windows work laptop could tick: "it should just make sure font end is very easy to run and never blocked and stuff like that". No ticket asks for a test on a particular computer or browser brand. The front end must run anywhere and never be blocked: every request stays on CRAFT's own address, nothing to install, no extension, permission prompt, service worker or WebSocket needed, every view fits at 1280x720 and 1536x864, and one command starts it all. One e2e check proves it (`runs-anywhere.spec.js`, #1180); tickets cite it. This replaces the "Owner checks" list of the line above.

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

