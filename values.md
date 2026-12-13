# Values: one address for every number

A value is one number or word with its unit, such as an engine's tested performance, 343 s. It lives on the file it came from, and every Version of that file keeps its own reading. This page says what works now and what the owner decided on Dec 13 for the Dec 18 demo.

## What works now

- Every file carries a table of its values, kept with each Version. "Make it a value…" turns a paragraph, a cell, a row or a notebook output into one.
- A notebook reads values by name at a chosen Version: `craft.values("HotFire Workbook", version=8)["isp2_vac_s"]`.
- Ctrl/⌘+K in a notebook cell inserts a value reference.
- A link to a file at an older Version is marked Out of date when a newer Version is posted, with Update to latest. See [links](spaces.md#links-and-tags).

## What was decided

| Rule | What it means for you |
|---|---|
| By name, never by position | You pick "isp2_vac_s", not "column 4, row 7". Insert a row and nothing breaks |
| One address | `kestrel/hotfire_workbook@v8/values/isp2_vac_s` names the space, the file, the Version and the value. A rename or a move never breaks it |
| One route | The same address is the link you click and the line your code reads, checked against the same access rules |
| Pinned to a Version | A reference in a memo or a sheet always means the Version it was made from. Documents never change on their own |
| Told, not changed | When a newer Version changes the reading, your reference turns amber: "343 → 340 s · v8 is newer". The same reading stays grey |
| Update only in a Draft | Get latest shows the difference first. An approved document never offers it: changes need a new Version |
| Autocomplete | Type a file's name and see its Versions, then its values with their readings and units, before you use them |
| Two ways to copy | Copy reference (the default) keeps the link. Copy number gives "343 [HotFire v7]", the number with its source |
| SQL tables say what they are | "SQL table · 48,000×6", like every other kind |
| Every run remembers what it read | "Why 224.3?" lists each input with its Version and owner |

## Status

| Item | Status | Ticket |
|---|---|---|
| Values list on every file, Copy reference, paste into notebooks and documents | Being built for Dec 18 | #1202 |
| Autocomplete with readings; every pick pinned | Being built for Dec 18 | #1202 |
| A new upload re-reads each quoted value: same, changed (Accept or Keep) or broken | Being built for Dec 18 | #TBD-reread |
| Amber only on a changed reading; the record of what a run read | Being built for Dec 18 | #1115 |
| Link in a Word or Excel file that opens the file at its Version | Being built for Dec 18 | #1242 |
| A value card that opens from a link | Next | #1242 |

What is not built yet is listed on the [roadmap](roadmap.md#demo-v4).

## See also

[Notebooks](notebooks.md#inputs), [tables](tables.md), [Sprout](sprout.md#values-and-their-uses), [Graph](graph.md) and the [app gallery](gallery.md).
