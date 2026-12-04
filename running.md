# Dependencies

The tech stack and every dependency with its pinned version and documentation link, from `.github/agent/deps.md` and the code manifests. Versions from `main` at `72bb8d4` (2026-12-04).

## Stack overview

- **Back end**: Python 3.12.13, standard library HTTP server, sqlite3, threading. PostgreSQL 18 with pgvector (0.8.7-pg18) via psycopg 3 (unpinned, newest at each image build).
- **Front end**: React 19 + Mantine 8, built by Vite 8.4.1 with `@vitejs/plugin-react` 6.3.1, in `web/react` (branch `port/react`). The SolidJS front end in `web/src` remains deployed for the Dec 18 demo; the port is built batch by batch and replaces it after the demo.
- **Office files**: Collabora Online 26.04.6.1.1 (CRAFT editor for Word, Excel, PowerPoint) via WOPI.
- **Machine jobs**: Alpine‑based micro‑VM (Cloud Hypervisor), Python 3.12‑alpine image; launcher on a Linux host with `/dev/kvm`.
- **Container images**: `node:22-alpine`, `python:3.12-alpine`, `debian:trixie-20261104-slim`.

## Front end (`web/package.json`, React port)

| Package | Version | Docs |
|---|---|---|
| react | 19.3.1 | [react.dev/llms.txt](https://react.dev/llms.txt) |
| react-dom | 19.3.1 | [react.dev/llms.txt](https://react.dev/llms.txt) |
| vite | 8.4.1 | [vite.dev/llms.txt](https://vite.dev/llms.txt) |
| @vitejs/plugin-react | 6.3.1 | [github.com](https://github.com/vitejs/vite-plugin-react/tree/main/packages/plugin-react#readme) |
| @mantine/core | 8.3.18 | [v8.mantine.dev/llms.txt](https://v8.mantine.dev/llms.txt) |
| @mantine/hooks | 8.3.18 | [v8.mantine.dev/llms.txt](https://v8.mantine.dev/llms.txt) |
| @mantine/form | 8.3.18 | [v8.mantine.dev/llms.txt](https://v8.mantine.dev/llms.txt) |
| @mantine/charts | 8.3.18 | [v8.mantine.dev/llms.txt](https://v8.mantine.dev/llms.txt) |
| @mantine/dates | 8.3.18 | [v8.mantine.dev/llms.txt](https://v8.mantine.dev/llms.txt) |
| @mantine/modals | 8.3.18 | [v8.mantine.dev/llms.txt](https://v8.mantine.dev/llms.txt) |
| @mantine/notifications | 8.3.18 | [v8.mantine.dev/llms.txt](https://v8.mantine.dev/llms.txt) |
| @mantine/spotlight | 8.3.18 | [v8.mantine.dev/llms.txt](https://v8.mantine.dev/llms.txt) |
| @mantine/tiptap | 8.3.18 | [v8.mantine.dev/llms.txt](https://v8.mantine.dev/llms.txt) |
| ag-grid-community | 36.3.0 | [www.ag-grid.com](https://www.ag-grid.com/archive/36.3.0/react-data-grid/) + [llms.txt](https://www.ag-grid.com/llms.txt) |
| ag-grid-react | 36.3.0 | [www.ag-grid.com](https://www.ag-grid.com/archive/36.3.0/react-data-grid/) + [llms.txt](https://www.ag-grid.com/llms.txt) |
| @xyflow/react | 13.0.3 | [reactflow.dev](https://reactflow.dev/llms.txt) + [api-reference](https://reactflow.dev/api-reference) |
| @tiptap/react | 3.35.1 | [tiptap.dev/llms.txt](https://tiptap.dev/llms.txt) |
| @tiptap/starter-kit | 3.35.1 | [tiptap.dev/llms.txt](https://tiptap.dev/llms.txt) |
| @tiptap/extension-image | 3.35.1 | [tiptap.dev/llms.txt](https://tiptap.dev/llms.txt) |
| @tiptap/markdown | 3.35.1 | [tiptap.dev/llms.txt](https://tiptap.dev/llms.txt) |
| @tiptap/pm | 3.35.1 | [tiptap.dev/llms.txt](https://tiptap.dev/llms.txt) |
| @tiptap/static-renderer | 3.35.1 | [tiptap.dev/llms.txt](https://tiptap.dev/llms.txt) |
| zustand | 5.1.0 | [zustand.docs.pmnd.rs/llms.txt](https://zustand.docs.pmnd.rs/llms.txt) |
| dayjs | 1.11.19 | [day.js.org](https://day.js.org) |
| recharts | 3.11.3 | [github.com](https://github.com/recharts/recharts) |
| @fontsource-variable/hanken-grotesk | 5.3.0 | [fontsource.org](https://fontsource.org/fonts/hanken-grotesk) |
| @fontsource-variable/jetbrains-mono | 5.3.0 | [fontsource.org](https://fontsource.org/fonts/jetbrains-mono) |
| vitest | 5.1.2 | [vitest.dev/llms.txt](https://vitest.dev/llms.txt) + [api](https://vitest.dev/api/) |
| jsdom | 31.0.1 | [github.com](https://github.com/jsdom/jsdom#readme) |
| @testing-library/react | 16.3.3 | [github.com](https://github.com/testing-library/react-testing-library#readme) |
| @testing-library/user-event | 14.6.14 | [github.com](https://github.com/testing-library/user-event#readme) |
| @playwright/test | 1.65.2 | [playwright.dev](https://playwright.dev/docs/intro) + [api](https://playwright.dev/docs/api/class-playwright) |
| @axe-core/playwright | 4.14.1 | [github.com](https://github.com/dequelabs/axe-core/blob/v4.14.1/doc/API.md) |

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
| psycopg 3 (PostgreSQL driver) | 3, unpinned (newest at each image build) | [www.psycopg.org](https://www.psycopg.org/psycopg3/docs/) |
| PostgreSQL with pgvector | 0.8.7-pg18 | [www.postgresql.org](https://www.postgresql.org/docs/18/) [github.com](https://github.com/pgvector/pgvector/blob/v0.8.7/README.md) |
| Collabora Online + WOPI | 26.04.6.1.1 | [sdk.collaboraonline.com](https://sdk.collaboraonline.com/docs/) [learn.microsoft.com](https://learn.microsoft.com/en-us/microsoft-365/cloud-storage-partner-program/rest/) |

## Container images

| Image | Tag | Docs |
|---|---|---|
| node (Dockerfile) | 22-alpine | [hub.docker.com](https://hub.docker.com/_/node) |
| python (Dockerfile) | 3.12-alpine | [hub.docker.com](https://hub.docker.com/_/python) |
| debian (machine/Dockerfile) | trixie-20261104-slim | [hub.docker.com](https://hub.docker.com/_/debian) |

These are set in `Dockerfile` and `machine/Dockerfile`; the lock files (`machine/uv.lock`, `web/package-lock.json`) pin exact versions. The docs links are maintained by `agent/deps-docs.py` from `.github/agent/docs-map.yml`.
