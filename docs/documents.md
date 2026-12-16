---
title: Documents
description: Upload, write, edit, quote and download files in CRAFT.
---
# Documents

Write in CRAFT, or bring in the files you already have. Each one gets an owner, a history and a place in a space.

## Bring a file in

Choose **New › Upload files…**, or drop files on a space you can edit.

| You upload | It becomes |
|---|---|
| .md .txt .rst | A document |
| .docx | A Word document |
| .xlsx | A spreadsheet |
| .pdf | A PDF |
| .png .jpg .gif .webp | A picture |
| .csv .tsv | A [table](tables.md) |
| .ipynb .py .r .sql .js .sh | A [notebook](notebooks.md), or code you can read |

CRAFT opens each file in a machine of its own, with no network, so a bad file cannot reach anything else. The file shows as waiting until it has been read.

- A file is at most 50 MB. Very long files may need to be split.
- If a file cannot be read, CRAFT says why and keeps it as it came. You can still download it.
- One file that fails does not stop the others.

## Documents written in CRAFT

Headings, lists, links and tables work as you type, with a toolbar above. **Info › Outline** lists the headings. Drag one to move its whole section.

Two people can write in one document. If you both change the same paragraph, CRAFT [asks which to keep](versions.md#when-two-people-change-the-same-thing).

## Word and Excel files

Word and Excel files open in the CRAFT editor and fill the centre of the window. Formulas, charts, styles and tracked changes work, and the file you download is still an ordinary Word or Excel file.

- **One editor at a time.** Others can read the shared Version, and see who is editing.
- **Your edits are private** until you choose **Post…**. The Post window shows the paragraphs or cells that changed.
- **Suggest changes** in Word sends your tracked changes and comments to the owner to accept.
- **New › From a template…** starts from your group's template. **Save as template**, in a file's menu, makes one.
- **Make a table from it…**, in a workbook's menu, turns a sheet into a [table](tables.md). The workbook stays as it was.

The editor is built on Collabora Online.

## PDFs and pictures

A PDF shows its **Pages** or its **Text**. In Text, use **Find in this PDF**. A scanned page has no text to find, because CRAFT does not read words from pictures.

PDFs and pictures are not edited in CRAFT. Upload a new version instead.

## Quote another file

In a document, type `/` in an empty paragraph and choose **Insert a quote…**. Pick a file, then the part: a paragraph, a value, a cell, a column or a page.

The quote keeps the words of the Version you quoted. When the source has a newer Version, the quote says so and offers **Update to latest**. It never changes by itself. Someone who may not read the source does not see the quote.

## Download

**Download**, in a file's menu, gives you any Version, in the formats that kind allows. Pick several files to get a ZIP. A document saved as PDF keeps the words, not the layout.

**Upload a new version** takes a file you edited elsewhere and puts it on top of the same history.
