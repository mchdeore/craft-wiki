# Graph: see, change and track your work

The Graph draws a space's files as cards and the links between them as lines. It is a second, complete way to see, change and track a space and the process it holds, next to the list. This page says what works now and what the owner decided on Dec 13.

## What works now

- A space's Graph draws the files you may read and their links. Computed from is a solid line, Informed by a dashed one.
- Select a card to see its neighbours, open its Links tab, or trace what it was computed from.
- A link whose source has a newer Version is amber and names the newer Version.
- An older layout of the Graph can be opened read-only from History.

## What was decided

| Rule | What it means for you |
|---|---|
| Tags without a click | Every card shows its kind, status, Version and owner |
| Lines face their target | A line leaves the side of a card that faces the other card, and data flows left to right |
| Never through a card | Lines go around cards, notes and folder headers, and sit under the cards |
| Labels never cover anything | One label per line, on a solid pill near its target, pushed clear of cards and other labels |
| Follow the chain | Select a card and everything upstream and downstream lights; the rest fades |
| A full workspace | Filter by status (including Out of date), owner or kind; rename, move with Reverse, link, and post from a card |

## Status

| Item | Status | Ticket |
|---|---|---|
| Card tags, notes and mentions, moves with Reverse, As of and Compare | Demo lane | #1137 |
| Line rules: facing sides, never through a card, clear labels, chain lighting | Demo lane, being built for Dec 18 | #1137 |
| Filter by status, owner and kind; rename on a card | Demo lane, being built for Dec 18 | #1137 |
| "SQL table" on table cards | Being built for Dec 18 | #1137 |
| Tidy up: lay out the cards by data flow, only when asked, and undoable | Next | #1137 |
| Seal from an approved card | Next | #1241 |

Demo lane means it works in the demo build and its ticket brings it into CRAFT. What is not built yet is listed on the [roadmap](roadmap.md#demo-v4).

## See also

[Links and tags](spaces.md#links-and-tags), [values](values.md) and the [app gallery](gallery.md).
