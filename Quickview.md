# Quickview

Figures for `main` at `d7071dd`, computed by `agent/quickview.py` on 2026-12-03 20:01 UTC. No figure here is written by a model.

## Lines of code

| Language | app/ | web/ (Solid) |
|---|---|---|
| CSS | 0 | 1241 |
| HTML | 0 | 14 |
| JavaScript | 0 | 5719 |
| JavaScript (JSX) | 0 | 8634 |
| Python | 15682 | 0 |
| SQL | 94 | 0 |
| **All** | 15776 | 15608 |

## Tests

- Back-end cases (`@case` in `app/tests`): 347
- React tests (`test(` and `it(` in `web/react`): 0

## Issues by label

| Label | Open | Closed |
|---|---|---|
| ui | 54 | 59 |
| react-port | 30 | 11 |
| store | 15 | 32 |
| values | 13 | 16 |
| owner-request | 11 | 0 |
| tracking | 9 | 6 |
| on-hold | 8 | 0 |
| security | 8 | 25 |
| ops | 7 | 24 |
| needs-owner | 6 | 22 |
| office | 5 | 8 |
| owner-approved | 5 | 25 |
| docs | 3 | 6 |
| sprout | 3 | 18 |
| (no label) | 1 | 87 |
| agent:working | 1 | 0 |

## Last five merges

- `d7071dd` 2026-12-03: Agent bot: commit agent/versions.env, clearer failure messages (#884)
- `403a146` 2026-12-03: Agent workflows: repo read access for checkout jobs; health report on fntophub (#874)
- `b3df4ac` 2026-12-03: Glossary: values and parameters are one feature (#872)
- `ac7411e` 2026-12-03: Agent bot: review-only loop, /agent fix and /agent ship, triage, and reliability (#870)
- `a5caae1` 2026-12-03: Demo walk fixes and high-contrast look (#820)

## Last release

`release-2026-12-03-4`

## The React port

10 of 11 batch tickets (#851–#861) closed

## Agent spend this month

C$0.17 (US$0.12)

| Month | C$ | US$ |
|---|---|---|
| 2026-12 | C$0.17 | US$0.12 |, from the agent ledger.

## The agent's context

`context: ideals v2 · decisions 2026-12-03 · deps bbe9c0f · pack e3596c2`

Owner ideals: v2 (`.github/agent/ideals.md`). The last five owner decisions (`.github/agent/decisions.md`):

- 2026-12-03 [Process]: `/agent fix <direction>` is the only way the bot fixes a pull request: AGENT_MODEL, about US$3 a run. The owner's direction wins over the findings; every open thread it does not exclude is fixed with a test or refuted, replied to and resolved; the checks run on fntophub and the push starts a fresh review.
- 2026-12-03 [Process]: `/agent ship` is the owner's "yes, send this out": no review; every check on fntophub; a failing check fixed by AGENT_MODEL (only what fails, never a weakened test; at most 3 rounds, about US$4); then a squash merge as the owner (branch rules still apply), the branch deleted, the linked issue closed and open threads resolved ("shipped by owner"). On an issue it builds the ticket first. One Discord message; when the checks still fail, one short comment and `ship-failed`. The bot still never deploys: the auto-release timer ships main.
- 2026-12-03 [Process]: the bot comments on an issue only when the owner runs a command there (`/agent veto`, `/agent tix`, `/agent triage`); the ticket check on every new issue is dropped and runs only inside `/agent tix`. `/agent tickets` is renamed `/agent triage`.
- 2026-12-03 [Process]: `/agent triage` works from a comment on any issue or pull request, open or closed, and from the Actions Run workflow button (also `wiki`); its TL;DR goes on that item and on the tracking issue.
- 2026-12-03 [Process]: the bot runs unattended: rate limits are waited out and runs resumed, a missing deployment falls back (`*_FALLBACK` variables), a refused key or token stops with one Discord alert, the context pack is checked per job with a last good copy, reruns go on from the state in the summary comment, stuck items are re-queued once, `/agent cancel` stops a job, the spend warns at 80% and refuses at 100%, a daily health check runs, and the command-line agents are pinned (`agent/versions.env`). What each alert means: `.github/agent/RUNBOOK.md`.

## Dependencies and their docs

From `.github/agent/deps.md` (written by `agent/deps-docs.py`).

### npm: web/package.json

| Package | Version | Docs |
|---|---|---|
| `solid-js` | `1.9.20` | [docs.solidjs.com/llms.txt](https://docs.solidjs.com/llms.txt) |
| `vite` | `7.3.8` | [vite.dev/llms.txt](https://vite.dev/llms.txt) |
| `vite-plugin-solid` | `2.11.17` | [docs.solidjs.com/llms.txt](https://docs.solidjs.com/llms.txt) |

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

