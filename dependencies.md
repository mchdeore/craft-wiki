# Dependencies

What CRAFT is made with, and why each is there. The version given is the one in the file named; that file decides when they differ. Licences are in `THIRD-PARTY.md`.

No new dependency, table or service goes in without the owner's word. The best change deletes code or reuses what is there.

## The server and the workers

| What | Version | Why | Named in |
|---|---|---|---|
| Python | 3.12.13 | the language of the app; its own library is nearly all it needs | `.python-version` |
| psycopg, with its binary | the newest when the image is built | reaches PostgreSQL; the app's one library | `Dockerfile` |
| SQLite | as Python ships it | runs SQL over tables, in memory | `app/sql.py` |
| PostgreSQL with pgvector | PostgreSQL 18, pgvector 0.8.7 | keeps the library; compares vectors for search by meaning | `deploy/craft.yaml` |
| Alpine Linux | as `python:3.12-alpine` has it | the base of the image | `Dockerfile` |

Without a database the app needs Python alone.

## The screens

| What | Version | Why | Named in |
|---|---|---|---|
| React | 19.3.1 | draws the screens; the one package that reaches the browser | `web/package.json`, locked in `web/package-lock.json` |
| Vite | 8.4.1 | builds the screens, and serves them while developing | the same |
| Mantine | 8.3.18 | components and hooks | the same |
| AG Grid Community | 36.3.0 | data grids (no Enterprise; our own paste handler) | the same |
| React Flow (`@xyflow/react`) | 13.0.3 | maps and graphs | the same |
| Tiptap (`@tiptap/react` and extensions) | 3.35.1 | CRAFT text documents and notebook notes | the same |
| zustand | 5.1.0 | client state | the same |
| recharts | 3.11.3 | charts | the same |
| dayjs | 1.11.19 | dates and times | the same |
| Fontsource (Hanken Grotesk, JetBrains Mono) | 5.3.0 | fonts | the same |

This is the final stack, decided 2026-12-03 (#835). The front end was ported from SolidJS to React 19 + Mantine 8; the port is merged (#887) and `web/src` is now React on `main`. No other library without the owner (#841).

## The CRAFT editor

| What | Version | Why | Named in |
|---|---|---|---|
| Collabora Online (CODE) | 26.04.6.1.1 | opens and edits Word, Excel and PowerPoint files in the browser, whole; run unchanged but for its welcome | `deploy/collabora.yaml` |

## The machine

Python is as uv fetches it. Its libraries are chosen in `machine/pyproject.toml` and locked, with fingerprints, in `machine/uv.lock`. People's code uses them; CRAFT itself uses only the ones marked.

| What | Why |
|---|---|
| numpy (also CRAFT's), scipy, statsmodels, scikit-learn | numbers, statistics and models |
| pandas (also CRAFT's), pyarrow, duckdb | tables and files of data; a notebook is handed a table as a pandas data frame |
| matplotlib (also CRAFT's), vl-convert-python | charts |
| sympy, pint | algebra and units |
| pypdf (also CRAFT's) | the text of a PDF |
| openpyxl, python-docx, python-pptx, docxtpl | Office files |
| Debian trixie | the machine's disk, from a dated copy of its archive (`machine/Dockerfile`, `machine/build`) |
| Cloud Hypervisor v55.0 and its Linux kernel | run the machine; fetched by version and checked by fingerprint in `machine/build` |

The launcher uses Python's own library and the host's systemd.

## A cluster

| What | Version | Why | Named in |
|---|---|---|---|
| k3s | v1.37.2+k3s1 on a new VM | runs the parts, with the files in `deploy`, and keeps their secrets encrypted; fetching and deploying by itself is written for k3s | `deploy/vm.yaml` |
| Traefik | as k3s ships it | https, page headers and limits on how often one address may call | `deploy/traefik.yaml` |

Elsewhere than k3s, leave out or replace the Traefik parts and give the backup a volume.

## Work on CRAFT

| What | Version | Why | Named in |
|---|---|---|---|
| uv | 0.13.9 in the workflows | fetches Python and psycopg for the checks; locks the machine's libraries | `.github/workflows/checks.yml` |
| Node and npm | 22 | build the screens | `.github/workflows/checks.yml`, `Dockerfile` |
| Docker | any | the throwaway database; builds the images | |
| PostgreSQL's own programs | 18 | backup and restore, and the backup's case | `.github/workflows/checks.yml` |
| GitHub Actions | each pinned in its workflow | the checks, the images, the review and the wiki | `.github/workflows` |
| GitHub Pages | | this site | [how it is published](EDITING.md#how-it-is-published) |

The agents that review and build CRAFT are on [their own page](agent-bot.md).

## Hosted models

Optional: one model answers for Sprout and one makes vectors. They are named in the settings (`.env.example`) and asked over HTTPS with no library of their makers. `CRAFT_MODEL_API` picks which of two hosted providers' APIs Sprout's is asked through.

## The agent system

The agent bot runs on the CI machine and the main machine with three hosted models (AGENT_MODEL, AGENT_REVIEW_MODEL, AGENT_WIKI_MODEL), pinned command-line agents (`agent/versions.env`) and a shared monthly spend cap of C$500 (AGENT_CAP=US$350.48 as of Dec 4, 2026; the React port's earlier runs of US$88.04 carried over (#904)). Before using a library API, read the pinned version's docs from `.github/agent/deps.md`; don't rely on memory. Each command runs its own role (`.github/agent/roles/`). The bot never deploys or ships, and never touches production, the gate database or the k8s craft namespaces.

## New pages

The following pages were added from the design library (`docs/design/`, `docs/vision/`, `.github/agent/ui/`):

- [Vision](vision.md) – the store vision, product goals and architectural principles
- [Design system](design-system.md) – tokens, components and layout rules
- [Feature map](feature-map.md) – every feature in the code, who may use it and how to reach it
- [Glossary](glossary.md) – one name per feature, the code's words
- [Design principles](design-principles.md) – the ideals that guide every change
- [Store vision](store-vision.md) – the object store's ideal shape and how changes flow through it
