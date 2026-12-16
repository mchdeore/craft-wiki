---
title: Graph and links
description: See what a file was made from, what uses it, and what is out of date.
---
# Graph and links

A link says that one Version rests on another. The Graph draws a space's files as cards, with the links between them as lines.

![A cost team's Graph, with the program's own Graph folded inside it](../images/gallery/graph-nested.jpg)

*From the demo build. The card design shown is in <span class="pill pill-demo">Preview</span>.*

## See a space as a Graph

Open a space and choose **Graph**. Cards show each file's kind, title, Version and state. Folders open and close in place.

- Select a card to light up what it connects to.
- Drag a card to place it, if you may edit the space. Scroll to zoom, and choose **Fit** to see it all.
- You see a file or a link only if you may read it.

## Link two files

Open **Links** on the right to add one. There are two kinds.

| Link | Means |
|---|---|
| Computed from | This result was worked out from that Version. A solid line. |
| Informed by | A person used that Version to decide or write this. A dashed line. |

**Used by** lists the other direction. Each link keeps the exact Version it was made with. Saving a query as a table, or quoting a file, makes the link for you.

## Out of date

When a source gets a newer Version, whatever was computed from it says **Out of date**. Nothing changes by itself. Open the link, see what moved, and choose **Update to latest** when you are ready. This moves the link only. Change the file itself, or run the notebook again, first.

## Trace a result

**Show in Graph**, in **Links**, follows a result back through everything it was computed from. It does not follow Informed by links yet.

## Earlier layouts

**History**, on a space, opens an older Version of its Graph and shows what was added or moved. You can restore it.

## Coming

| What | Status |
|---|---|
| Status, Version, owner and values on every card | <span class="pill pill-demo">Preview</span> |
| Filter the Graph by status, owner or kind | <span class="pill pill-demo">Preview</span> |
| A placeholder card for work that is expected, which becomes the file when it arrives | <span class="pill pill-demo">Preview</span> |
| Notes on the Graph that mention people and reach their Inbox | <span class="pill pill-demo">Preview</span> |
| Trace from a card, through Informed by links too | <span class="pill pill-demo">Preview</span> |
| **Reverse** a move with one click, links and all | <span class="pill pill-demo">Preview</span> |
| **As of** an earlier date, and compare it with today | <span class="pill pill-demo">Preview</span> |
| Lines that go around cards, with labels that cover nothing | <span class="pill pill-demo">Preview</span> |
| **Tidy up**: lay the cards out by how data flows, only when you ask | <span class="pill pill-next">Next</span> |

![Tracing a budget figure back through the schedule and the change request to the test](../images/gallery/trace-upstream.jpg)

*From the demo build. The filter, the notes and this card design are in <span class="pill pill-demo">Preview</span>.*
