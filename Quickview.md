# Quickview

Figures for `main` at `ad71214`, computed by `agent/quickview.py` on 2026-12-04 06:52 UTC. No figure here is written by a model.

## Lines of code

| Language | app/ | web/ (Solid) |
|---|---|---|
| CSS | 0 | 1065 |
| HTML | 0 | 28 |
| JavaScript | 0 | 9346 |
| JavaScript (JSX) | 0 | 14568 |
| Python | 16343 | 0 |
| SQL | 94 | 0 |
| Shell | 0 | 77 |
| **All** | 16437 | 25084 |

## Tests

- Back-end cases (`@case` in `app/tests`): 376
- React tests (`test(` and `it(` in `web/react`): 0

## Issues by label

| Label | Open | Closed |
|---|---|---|
| ui | 69 | 70 |
| owner-request | 48 | 2 |
| store | 17 | 32 |
| ops | 16 | 25 |
| values | 12 | 18 |
| tracking | 10 | 6 |
| security | 9 | 25 |
| office | 8 | 8 |
| on-hold | 8 | 0 |
| needs-owner | 6 | 19 |
| owner-approved | 5 | 25 |
| sprout | 4 | 18 |
| agent:working | 3 | 0 |
| docs | 3 | 7 |
| (no label) | 1 | 88 |
| react-port | 0 | 12 |

## Last five merges

- `ad71214` 2026-12-04: Builder role: the feature map's Status cell takes only its four values (#951)
- `8684e2d` 2026-12-04: Ledger test: expect the Dec 3 Azure correction (#945)
- `066f21c` 2026-12-03: Spend ledger: count Azure's Dec 3 model bill the ledger missed (#938)
- `8c3b710` 2026-12-03: Agent bot: less waiting for runners, faster checks, setup checked before spend, ledger reservations (#928)
- `38c549e` 2026-12-03: Agent bot: leaner and faster, correct spend, asks the owner only when needed, cost receipt on merge (#926)

## Last release

`release-2026-12-04-4`

## The React port

11 of 11 batch tickets (#851–#861) closed

## Agent spend this month

C$421.54 (US$295.48)

| Month | C$ | US$ |
|---|---|---|
| 2026-12 | C$421.54 | US$295.48 |, from the agent ledger.

## The agent's context

`context: ideals v2 · decisions 2026-12-04 · deps a6834f0 · pack 62756af`

Owner ideals: v2 (`.github/agent/ideals.md`). The last five owner decisions (`.github/agent/decisions.md`):

- 2026-12-04 [Process]: GitHub only, no Discord. Every agent action leaves a short comment in its item's history: "🔍 Reviewing…" at the start and the result at the end ("✅ Review: nothing found, merging.", the findings, or the failure). Alerts with no item go on one alerts issue (`vars.AGENT_ALERTS_ISSUE`). Every issue and pull request the bot makes gets a milestone (its ticket's, else the next due), so milestones track everything in one place.
- 2026-12-04 [Front end and stack]: #887 is merged: `web/src` is React 19 + Mantine 8 on `main`, and the Solid front end is gone. Where the criteria name `web/react` or `port/react`, they mean `web/src` and `main`; the Dec 18 demo runs on `main`, which is React. This supersedes the 2026-12-03 lines that put the demo on Solid `main` and the port on `port/react`.
- 2026-12-04 [Process]: no tracking issue and no Discord: this supersedes every earlier line that names either. The `agent:ready` label is retired.
- 2026-12-04 [Process]: the bot's prompt carries the full criteria, `docs/feature-map.md` and `app/design/README.md` only for a change to `web/` or `app/` (and the wiki), an index otherwise; codex reads no `AGENTS.md` of its own. A model never commits: the runner commits with its `title`. A re-review under the same rules focuses on the commits after the last finished review and sees the open threads. Light jobs (`agent-watch`, `deps`, `agent-context`, the health report) run on fnhub; main's checks and image build only main's newest commit; a run never plans to spend past the cap; ledger corrections go in `ledger-adjust.tsv`.
- 2026-12-04 [Process]: before its model call each run reserves its limit (`AGENT_RUN_MAX`) in the shared ledger, so of runs starting together near the cap at most one passes; a reservation ends at the run's next row or release, or after `AGENT_RESERVE_TTL_MIN` (270) minutes; Foundry's budget block stays the backstop. A runner off fntophub never sums its own local ledger: it reads fntophub's over ssh, and an unreadable ledger holds the run (#910, #911).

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

