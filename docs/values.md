---
title: Values
description: Name a number once, use it by name, and know when it changes.
---
# Values

A value is a named number or word with its unit, such as *dry mass, 1250 kg*. It lives in the file it came from, and each Version of that file keeps its own reading.

Use values by name, never by position. Adding a row to a sheet breaks nothing.

## Make a value

- Select a paragraph, a cell or a result, and choose **Make it a value…**.
- Or open **Info › Values** and choose **Add value**. Give it a name, a reading and, if you like, a unit and a note.
- Or choose **Publish** beside a [notebook](notebooks.md#share-the-answer) result.

## Use a value

| Where | How |
|---|---|
| A notebook | **Add input**, or `craft.values("HotFire Workbook", version=8)["isp2_vac_s"]` |
| SQL | `select name, value, unit from "Budget memo values"` |
| A document | **Insert a quote…**, then pick the value |

## See what changed

**Info › Values** lists every value in a file. **Compare** shows what was added, removed or changed between two Versions. Pick a value to see what uses it.

When a value changes, the people who own the files that use it are told, if they may read both. **Update uses** shows the old and new readings side by side. Nothing changes until you choose **Apply**.

## Coming

| What | Status |
|---|---|
| Type a file's name and see its values, with readings, Versions and owners | <span class="pill pill-demo">Preview</span> |
| **Insert from CRAFT** in Word and Excel: a value, a figure or an approval, pinned to its Version | <span class="pill pill-demo">Preview</span> |
| A source card: click a figure in a memo to see the run, the inputs and who ran it | <span class="pill pill-next">Next</span> |
| An amber mark only when the reading itself changed: "343 → 340 s" | <span class="pill pill-next">Next</span> |
| **Get latest** in a workbook, with the difference shown before you accept it | <span class="pill pill-next">Next</span> |

An approved document will never update by itself. A change needs a new Version.

![The source card of a figure in a memo: the notebook run and every input, each with its Version](../images/gallery/figure-source.jpg)

*From the demo build. The source card is <span class="pill pill-next">Next</span>.*
