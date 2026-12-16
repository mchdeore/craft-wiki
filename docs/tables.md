---
title: Tables
description: Typed tables in CRAFT, SQL questions across them, and columns filled by a formula.
---
# Tables

A table holds rows and typed columns. Use one when people or code will ask questions of the data.

![A table with a unit on each column heading](../images/gallery/table-units.jpg)

*From the demo build. Units on column headings are in <span class="pill pill-demo">Preview</span>.*

## Make a table

- **New › Table** starts an empty one.
- Upload a .csv or .tsv file. The first line names the columns.
- Choose **Make a table from it…** in a workbook's menu.

## Columns and types

CRAFT picks each column's type from what it holds. Change it, rename it or sort by it from the column's menu.

| Type | Holds |
|---|---|
| Text | Any words |
| Whole number | 1, 2, 3 |
| Number | Any number |
| Exact decimal | A number kept digit for digit, with no rounding |
| Date | A day, such as 2026-01-31 |
| Yes/No | A box to tick |
| Person | Someone who can sign in |
| Tag | A tag on that row |

A value that does not fit its column is refused, so a typing slip cannot spoil the data. Whole numbers that start with a zero keep every digit.

## Rows

Type in a cell to edit it. **Filter rows** and **Any tag** narrow what you see, and change nothing in the table. Pick rows by number to remove them.

## Ask in SQL

Choose **Query** on a table. The tables and sheets you can read are listed on the right. Click a name to add it.

```sql
select part, sum(cost) as total
from "Costs"
group by part
order by total desc
```

- Press **Run** or Ctrl+Enter. A query only reads, and uses your access.
- Put a table's title in double quotes. Name a workbook's sheet as `"Workbook/Sheet"`.
- See the answer as **Grid**, **Tree**, **Graph** or **Chart**, and download it.
- **Save as table** keeps the answer, with links to the Versions it read.
- **Save view…** keeps the question, to run again.

**Change rows…** runs one insert, update or delete. It shows how many rows will change and asks first.

A query stops after a few seconds, and returns at most 10,000 rows.

## Formulas

Under **Formulas**, a formula fills one column by running a Python function over others. The function lives in a notebook or a document.

```python
def total(price, quantity):
    return float(price) * quantity
```

A formula runs when you ask, not by itself. Before it runs code someone else wrote, CRAFT shows you what it reads and where it writes, and asks you to agree.
