# Dependencies

The tech stack and every dependency with its pinned version and documentation link, from `.github/agent/deps.md` and the code manifests. Versions from `main` at `d7071dd` (2026-12-03).

## Stack overview

- **Back end**: Python 3.12.13, standard library HTTP server, sqlite3, threading. PostgreSQL 18 with pgvector (0.8.7-pg18) via psycopg 3 (unpinned, newest at each image build).
- **Front end (SolidJS, being ported to React)**: solid-js 1.9.20 built by Vite 7.3.8 with vite-plugin-solid 2.11.17. React 19 + Mantine 8 is final for the port (`web/react` on branch `port/react`).
- **Office files**: Collabora Online 26.04.6.1.1 (CRAFT editor for Word, Excel, PowerPoint) via WOPI.
- **Machine jobs**: Alpine‑based micro‑VM (Cloud Hypervisor), Python 3.12‑alpine image; launcher on a Linux host with `/dev/kvm`.
- **Container images**: `node:22-alpine`, `python:3.12-alpine`, `debian:trixie-20261104-slim`.

## Front end

| Package | Version | Docs |
|---|---|---|
| solid-js | 1.9.20 | [docs.solidjs.com/llms.txt](https://docs.solidjs.com/llms.txt) |
| vite | 7.3.8 | [vite.dev/llms.txt](https://vite.dev/llms.txt) |
| vite-plugin-solid | 2.11.17 | [docs.solidjs.com/llms.txt](https://docs.solidjs.com/llms.txt) |

The React port uses the same Vite build chain; Mantine 8, AG Grid Community (own paste handler, no Enterprise), React Flow (maps), Tiptap (documents and notebook notes), and zustand (client state).

## Back end (Python packages in `machine/pyproject.toml`)

| Package | Version | Docs |
|---|---|---|
| docxtpl | 0.20.2 | [github.com](https://github.com/elapouya/python-docx-template) |
| duckdb | 2.0.0 | [duckdb.org](https://duckdb.org/docs/stable/clients/python/overview) |
| matplotlib | 3.11.2 | [matplotlib.org](https://matplotlib.org) |
| numpy | 2.5.5 | [numpy.org](https://numpy.org/doc/) |
| openpyxl | 3.1.5 | [openpyxl.readthedocs.io](https://openpyxl.readthedocs.io/en/stable/) |
| pandas | 3.1.1 | [pandas.pydata.org](https://pandas.pydata.org/docs/) |
| pint | 0.26.2 | [pint.readthedocs.io](https://pint.readthedocs.io/) |
| pyarrow | 26.0.1 | [arrow.apache.org](https://arrow.apache.org/docs/python) |
| pypdf | 7.1.0 | [pypdf.readthedocs.io](https://pypdf.readthedocs.io/en/latest/) |
| python-docx | 1.2.0 | [python-docx.readthedocs.org](https://python-docx.readthedocs.org/en/latest/) |
| python-pptx | 1.0.2 | [python-pptx.readthedocs.io](https://python-pptx.readthedocs.io/en/latest/) |
| scikit-learn | 1.9.1 | [pypi.org](https://pypi.org/project/scikit-learn/#files) |
| scipy | 1.18.1 | [docs.scipy.org](https://docs.scipy.org/doc/scipy/) |
| statsmodels | 0.15.0 | [www.statsmodels.org](https://www.statsmodels.org/stable/index.html) |
| sympy | 1.14.0 | [sympy.org](https://sympy.org) |
| vl-convert-python | 1.9.0.post1 | [github.com](https://github.com/jonmmease/vl-convert) |

## Platform

| Part | Version | Docs |
|---|---|---|
| Python 3.12.13 (server stack: http.server, sqlite3, threading) | 3.12.13 | [docs.python.org](https://docs.python.org/3.12/) |
| psycopg 3 (PostgreSQL driver) | 3, unpinned | [www.psycopg.org](https://www.psycopg.org/psycopg3/docs/) |
| PostgreSQL with pgvector | 0.8.7-pg18 | [www.postgresql.org](https://www.postgresql.org/docs/18/) [github.com](https://github.com/pgvector/pgvector/blob/v0.8.7/README.md) |
| Collabora Online + WOPI | 26.04.6.1.1 | [sdk.collaboraonline.com](https://sdk.collaboraonline.com/docs/) [learn.microsoft.com](https://learn.microsoft.com/en-us/microsoft-365/cloud-storage-partner-program/rest/) |

## Container images

| Image | Tag | Docs |
|---|---|---|
| node (Dockerfile) | 22-alpine | [hub.docker.com](https://hub.docker.com/_/node) |
| python (Dockerfile) | 3.12-alpine | [hub.docker.com](https://hub.docker.com/_/python) |
| debian (machine/Dockerfile) | trixie-20261104-slim | [hub.docker.com](https://hub.docker.com/_/debian) |

These are set in `Dockerfile` and `machine/Dockerfile`; the lock files (`machine/uv.lock`, `web/package-lock.json`) pin exact versions. The docs links are maintained by `agent/deps-docs.py`.
