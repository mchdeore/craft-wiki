---
title: Notebooks
description: Run Python on the files and values in your library, and share the result as a Version.
---
# Notebooks

A notebook holds Python cells and notes, in order. Use one to work out an answer that others can check and run again.

![A notebook's result: 216.8 kg of payload and an 8.4 % margin, with its inputs named above](../images/gallery/notebook-result.jpg)

*From the demo build. The result tiles, and the source and Version on each input, are in <span class="pill pill-demo">Preview</span>.*

## Write it

Add a **Code** or **Note** cell. Notes take headings and formatting. Uploaded .ipynb files open as notebooks. An uploaded code file shows as code you can read.

## Inputs

**Add input** picks a file or a value you can read, and gives it a name to use in your code. Select an input to see its source and Version. An input reads the latest Version each time you run.

| Input | In your code |
|---|---|
| A table, or a range of a sheet | A pandas data frame |
| A value, **Latest** | Its reading |
| A value, **Over time** | A series with one reading for each Version |
| A number or text control | What you set in the notebook |

You can also read by name in a cell. **Insert reference**, or Ctrl+K, writes the line for you.

```python
runs = craft.table("Hot fire runs", version=8)
values = craft.values("HotFire Workbook", version=8)
costs = craft.sql('select * from "Costs"')
```

Name a version, and the same cell gives the same answer next year.

## Run it

**Run all** runs every cell from the top. **Run to here**, in a cell's menu, stops at that cell.

- Each run starts fresh, in a machine used only for that run. It has no network, and ends after ten minutes.
- It runs with your access, whoever wrote the code. Before you run someone else's code, CRAFT shows you what it reads and asks.
- If you can only read a notebook, **Run my copy** runs a copy of your own.
- Outputs are yours alone and clear when you close the notebook. Publish or Post what others need.

numpy, pandas, scipy, matplotlib, scikit-learn, statsmodels, sympy, pint and duckdb are ready to import. You cannot install others.

## Share the answer

- **Publish**, beside a result, names it as a [value](values.md) others can use. It remembers the notebook and the inputs behind it.
- **Post…** shares the notebook itself as a [Version](versions.md).
- **Download** gives you a Jupyter or Python file.

## Coming

| What | Status |
|---|---|
| See an input's reading, Version and owner without opening it, and keep it on one Version | <span class="pill pill-demo">Preview</span> |
| Key results as tiles with units, above the chart | <span class="pill pill-demo">Preview</span> |
| Save a chart as a figure that knows its source, for use in a memo | <span class="pill pill-demo">Preview</span> |
| Ask Sprout to turn equations into code, with each line tied to its term | <span class="pill pill-next">Next</span> |
