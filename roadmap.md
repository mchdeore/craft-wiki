# Roadmap

What CRAFT does not do yet. The other pages say what it does now.

The Dec 18 demo runs on `main` with React 19 + Mantine 8. The items below are planned for after it.

## After Dec 18

### Storage, SQL and operations

| What | Now | Planned | Tracking |
|---|---|---|---|
| Per-object PostgreSQL tables | all objects in one library; the `REAL_TABLES` flag (off by default) enables typed table copies (`app/real_tables.py`) | per-object tables for growth and isolation – started behind a flag (owner decision 2026-12-06) | #508, #507 |
| Staging environment | dev namespace on the cluster, made by `deploy/dev` | a full staging namespace, production CI | #676, #714 |
| Thinning and deleting for good | objects are put in the bin; only the owner may remove for good | storage growth limits and permanent delete | #507 |

### Agent, security and sharing

| What | Now | Planned | Tracking |
|---|---|---|---|
| Sprout proposals reviewed in Changes | proposals are posted as changes; they wait, and a person applies or declines them in Changes (`app/agent.py`, `app/store.py` `push post`) | same, once settled | #797 |
| Approval wait per space | not built; `Store.approval_waits` is off (owner decision 2026-12-03, #816) | open decision (#803) | #803 |
| Audit log | no audit log | tracked for design | #558 |
| Run SQL per person | SQL runs as the library read (`app/sql.py`) | per-person permissions in SQL | #508 |

### React port (complete)

The port from SolidJS to React 19 + Mantine 8 is merged on `main` (#887). All 11 batch tickets (#851–#861) are closed. No further port work is planned; the Dec 18 demo runs on `main` (owner decision 2026-12-04).

## Deferred

Put off, or not decided yet.

| What | Now |
|---|---|
| Running a skill's steps as a workflow, with a screen to build and follow one | Sprout follows a skill for one message, and only proposes changes (`app/agent.py`) |
| Making a PowerPoint file from **+ New** | one uploaded is read and opened in the CRAFT editor (PowerPoint work waits until after Dec 18, owner decision 2026-12-03) |
| Schedules that queue jobs, as the person who last changed them | the kind is designed (`app/design/content.schedule.json`); nothing acts on it |
| Email in and out | the kind is designed (`app/design/content.email.json`); nothing reads or sends one |
| A vector for each section of a long object | one vector stands for a whole object, made from its first part (`app/index.py`) |
| Keeping a notebook's variables alive for a short time between runs | each run starts fresh (`app/notebook.py`); outputs also vanish on kernel restart or close (owner decision 2026-12-04) |
| A nightly check that replays a sample of objects | each read of a past version checks the copy it starts from |
| Comparing two different documents (not two versions of one) | only two versions of an object can be compared | #743 |
| Running code files (.py, .sql, .r, etc.) | files open read-only in a plain editor with no Run button; only `.ipynb` runs (owner decision 2026-12-04) | waits for an owner decision (#949) |

## Vision

- A small group keeps what it knows in one place, and can always say where a statement came from.
- Anything a person can do by hand they can ask of Sprout, through the same calls, with the same rights.
- Work that repeats becomes a workflow: steps anyone can read, each a job that leaves a record and can be run again.
- Nothing is lost: every state of every object can be read back.
- It stays light enough to run whole on one laptop, and moves to any cluster by a copy.
