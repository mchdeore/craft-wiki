# Quickview

Figures for `main` at `0470d8e`, computed by `agent/quickview.py` on 2026-12-03 23:41 UTC. No figure here is written by a model.

## Lines of code

| Language | app/ | web/ (Solid) |
|---|---|---|
| CSS | 0 | 1065 |
| HTML | 0 | 28 |
| JavaScript | 0 | 9346 |
| JavaScript (JSX) | 0 | 14568 |
| Python | 15718 | 0 |
| SQL | 94 | 0 |
| Shell | 0 | 77 |
| **All** | 15812 | 25084 |

## Tests

- Back-end cases (`@case` in `app/tests`): 348
- React tests (`test(` and `it(` in `web/react`): 0

## Issues by label

| Label | Open | Closed |
|---|---|---|

## Last five merges

- `0470d8e` 2026-12-03: Spend cap: $500, models unchanged (#890)
- `5d49f9a` 2026-12-03: React port: replace the Solid front end with React 19 + Mantine 8 (#841–#861) (#887)
- `94a72ae` 2026-12-03: Agent bot: fix two review findings from #888 (#889)
- `9f17508` 2026-12-03: Agent bot: setup finds uv on any runner, checks its tools first, and says why it failed (#888)
- `8f5f05d` 2026-12-03: Checks on fntophub: uv's own Python, and any free port for the test database (#886)

## Last release

`release-2026-12-03-4`

## The React port

0 of 11 batch tickets (#851–#861) closed

## Agent spend this month

C$2.59 (US$1.82)

| Month | C$ | US$ |
|---|---|---|
| 2026-12 | C$2.59 | US$1.82 |, from the agent ledger.

## The agent's context

`context: ideals v2 · decisions 2026-12-03 · deps a6834f0 · pack 42bb317`

Owner ideals: v2 (`.github/agent/ideals.md`). The last five owner decisions (`.github/agent/decisions.md`):

- 2026-12-03 [Process]: `/agent ship` is the owner's "yes, send this out": no review; every check on fntophub; a failing check fixed by AGENT_MODEL (only what fails, never a weakened test; at most 3 rounds, about US$4); then a squash merge as the owner (branch rules still apply), the branch deleted, the linked issue closed and open threads resolved ("shipped by owner"). On an issue it builds the ticket first. One Discord message; when the checks still fail, one short comment and `ship-failed`. The bot still never deploys: the auto-release timer ships main.
- 2026-12-03 [Process]: the bot comments on an issue only when the owner runs a command there (`/agent veto`, `/agent tix`, `/agent triage`); the ticket check on every new issue is dropped and runs only inside `/agent tix`. `/agent tickets` is renamed `/agent triage`.
- 2026-12-03 [Process]: `/agent triage` works from a comment on any issue or pull request, open or closed, and from the Actions Run workflow button (also `wiki`); its TL;DR goes on that item and on the tracking issue.
- 2026-12-03 [Process]: the bot runs unattended: rate limits are waited out and runs resumed, a missing deployment falls back (`*_FALLBACK` variables), a refused key or token stops with one Discord alert, the context pack is checked per job with a last good copy, reruns go on from the state in the summary comment, stuck items are re-queued once, `/agent cancel` stops a job, the spend warns at 80% and refuses at 100%, a daily health check runs, and the command-line agents are pinned (`agent/versions.env`). What each alert means: `.github/agent/RUNBOOK.md`.
- 2026-12-03 [Process]: the shared spend cap is raised to $500 (AGENT_CAP); the models stay as they are.

## Dependencies and their docs

From `.github/agent/deps.md` (written by `agent/deps-docs.py`).

### npm: web/package.json

| Package | Version | Docs |
|---|---|---|
| `@axe-core/playwright` | `4.14.1` | [github.com](https://github.com/dequelabs/axe-core/blob/v4.14.1/doc/API.md) |
| `@fontsource-variable/hanken-grotesk` | `5.3.0` | [fontsource.org](https://fontsource.org/fonts/hanken-grotesk) |
| `@fontsource-variable/jetbrains-mono` | `5.3.0` | [fontsource.org](https://fontsource.org/fonts/jetbrains-mono) |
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

