---
title: Official documentation
---
# CRAFT official documentation

CRAFT is a place for a small group to keep what it knows and work on it together: documents, tables, notebooks, files and conversations, each an object in one library. Every change is a version, and the library itself decides who may see what.

The back end lives in `app/` (the store, the server, the worker and the jobs) and the front end in `web/src` (React 19 + Mantine 8, after the port from SolidJS was merged with #887). Every object lives in one library and is read and changed by the same eight calls.

You use it in a browser. Someone who looks after CRAFT makes your account; there is no sign-up.

## At a glance

| Question | Answer |
|---|---|
| What can I put in it? | Texts, Word, Excel, PowerPoint and PDF files, tables, notebooks, values, conversations and skills. See [user features](user-features.md). |
| Who sees what I make? | You, until you share it. An admin sees everything. Where CRAFT is set up with hosted models, some of its text is sent to them: see [search](search.md#by-meaning) and [Sprout](sprout.md#what-leaves-craft). See also [sharing](spaces.md#sharing). |
| Can two people work on one thing? | Yes. Each edits a draft and saves it. Different pieces both land. See [saving](spaces.md#saving). |
| Can I get an old version back? | Yes, unless the object was removed for good or its early history was joined into one change. Every save is a version. See [versions](spaces.md#versions-and-restore). |
| Can I link one thing to another? | Yes: a paragraph, a row, a cell or a whole document can be linked to another, or to a part of one, and is marked when that changes. See [links](spaces.md#links-and-tags). |
| Can it run code? | Yes: Python in notebooks and in table formulas, in a small machine used once, with no network. Other code files (`.py`, `.sql`, `.r`) open read-only. See [notebooks](notebooks.md) and [machines](machines.md). |
| Is there an assistant? | Sprout. It reads what you may read and proposes changes that you make or decline. See [Sprout](sprout.md). |

To see it first, watch [the videos](videos.md), or start at the [CRAFT home page](index.html).

## The Dec 18 demo

- [App gallery](gallery.md): stills from the demo in story order, each labelled Built, Demo lane or Next.
- [Values: one address for every number](values.md)
- [Graph: see, change and track your work](graph.md)
- [Sprout: skills that do the tedious steps, you approve](sprout-skills.md)
- [What was decided on Dec 12 and 13](decisions.md#demo-v4), and what is still open.

## Getting started

See [getting started](getting-started.md) for how to sign in, find your way around, and make your first document, table or notebook.

## User features

See [user features](user-features.md) for what you can do in CRAFT: documents, tables, notebooks, values, search, Sprout, sharing and more.

## Screens

See [screens](screens.md) for a visual tour of every part of the CRAFT screen, in the order a new user meets it.

## Design principles and glossary

- [Vision](vision.md): the long-term goals for CRAFT's store, objects and performance.
- [Design principles](design-principles.md): the ideals that guide every UI decision.
- [Design system](design-system.md): the shared colours, type scale, spacing and components.
- [Glossary](glossary.md): what every CRAFT term means.
- [Feature map](feature-map.md): every feature, who may use it, how to reach it, and its status.

## For developers

These pages are for people who run or change CRAFT:

- [Architecture](architecture.md): the parts of CRAFT and how they connect.
- [Machines](machines.md): where a person's code runs and uploaded files are read.
- [Running and backing up](running.md)
- [Development](development.md)
- [Dependencies](dependencies.md)
- [Agent bot](agent-bot.md): who builds, reviews and merges CRAFT, and how each is started and stopped.
- [Roadmap](roadmap.md)
- [State](state.md): what is done, in progress and blocked.
- [Decisions](decisions.md): the design choices and owner decisions behind CRAFT.
- [Editing this site](EDITING.md)

Some pages name files of the code. The code is in a private repository, and the pages make sense without it.

CRAFT is not open source. Its code may not be run or used without its owner's written permission. Copyright (c) 2026 Marc Etienne Chedore (mchdeore); see the [license](https://github.com/mchdeore/craft-wiki/blob/main/LICENSE).

## On GitHub

Every pull request is reviewed by the agent bot: it critiques, labels `agent-approved` or `needs-owner`, and starts automatic fixes. The merge gate merges `agent-approved` pull requests once every check passes. The owner runs `/agent fix`, `/agent ship`, `/agent tix`, `/agent veto`, `/agent ideals`, `/agent triage` and `/agent cancel`. The bot never deploys. The official documentation is rewritten after every fifth merge. See [agent bot](agent-bot.md) for the full command reference.
