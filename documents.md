# Documents

You bring a file in by dropping it on a [space](spaces.md#spaces) or with **Upload files**, in **+ New** or in a space. You need edit on the space. It becomes an object, named after the file, which you edit in the browser and download again as a file.

The object is there at once, and the file is read into it by a [job](notices.md#jobs) of yours, which shows under **Running** in the Inbox, in a [machine](machines.md). Until then it says that the file waits or is being read, and you can cancel that, share it, or download the file as it came. You can make a copy of it once it is read, and of a PDF at once. Where there is no machine, it waits. If the file cannot be read, the object says why to everyone who sees it, and its sender is told in [notices](notices.md). The reason holds nothing of the file.

In every kind, a part that no longer gives a [value](sprout.md#values-and-their-uses) bound to it is marked stale, with what it says now, and a banner over the document says how many there are.

## What can be uploaded

| Ending | Becomes | Edited in CRAFT |
|---|---|---|
| .md .txt .rst | text | Its paragraphs |
| .docx | Word document | All of it, in the [CRAFT editor](#the-craft-editor) |
| .xlsx | Spreadsheet | All of it, in the CRAFT editor |
| .pptx | Presentation | All of it, in the CRAFT editor |
| .pdf | PDF | No |
| .csv .tsv | [table](tables.md) | Rows, columns, SQL and formulas |
| .ipynb .py .r .sql .js .sh | [notebook](notebooks.md) | Its cells; a code file is shown as code until it is opened as a notebook |

The screens refuse any other ending, the older .doc, .xls and .ppt among them.

## Limits

- A file is at most 50 MB. A text holds at most about 45 MB of text.
- A file can also hold too much for its size. About 100,000 rows by 12 columns of a table file, or 50,000 rows by 8 columns of a workbook, can be read. A table file has at most 4,000 columns. A larger one is not read: make it into several.
- A new version of a very large workbook can be read when about half of it at most is different. Upload one that differs more as a file of its own.
- A file that is damaged, locked with a password, or not what its ending says is not read. A text, table or code file must be plain text in UTF-8.

A file that is not read is kept as it came. The object says so, and to the one who sent it, in the browser it was sent from, why. Whoever may edit the object can have the file read again or upload another in its place. If the file was its first, it can also be downloaded as it came, and the object put in the bin. An object that had a version before keeps it, and **Keep it as it is** takes the new file off it again, whoever sent it, also while it still waits to be read.

When several files are uploaded, each is read by a job of its own, and **Running**, in the Inbox, lists them. One that is too large, empty or of another kind is refused before it is sent: the screen says why, and the rest are still sent.

## Text

- A blank line starts a new paragraph. Each paragraph is a piece of its own, so two people can write in one text at once.
- A text from a .md file shows its headings as headings. A formatting bar over it makes words bold or italic, makes lists, and links words to a web address. Other Markdown signs are shown as they are typed.
- Beside it, an outline of its headings goes to each, and moves a section by dragging it, or with Alt and the up and down arrows. A moved section keeps its paragraphs, so a link to one is not stale.
- Any other text is shown as it is typed.
- A download has one blank line between paragraphs, whatever the file had. It keeps the file's byte order mark and its CR LF line endings.

## The CRAFT editor

Word, Excel and PowerPoint files open in the CRAFT editor, the whole file laid out as it is. It is Collabora Online, run beside CRAFT.

- Opening one gives the file the whole window. One bar over it says **Back**, its title, how it stands, what you may do, **Share** and **Sprout**. **Back** closes the file.
- Whoever may edit the file edits it there. Whoever may only read it reads it there, and cannot change it.
- Each person edits their own copy of the file: nobody types in the same session as you. The editor's saves stay in your change, which only you have, and the bar says **Your change is not posted yet**.
- **Post** makes your change a new version of the file, in your name, and it is read again, so that search and Sprout have its words. **Discard** lets it go. Leaving with a change not posted asks first; until it is posted, a restart of CRAFT loses it.
- If someone else posted a version of the file since you began, your post is refused and nothing is written over. You can start again on the newest.
- Under the bar are the object's banners: a file being read, the values it uses that changed, or a change another person made.
- The first time in each browser, the editor shows its welcome: Welcome to the CRAFT document editor, spreadsheet editor or presentation editor, by the file open, and Built on Collabora Online.
- If the editor does not start within 20 seconds, the bar says so and offers **Download**.
- The words that search and Sprout read come from CRAFT's own reading of the file, as for an upload. Words that Word's track changes marks as deleted are read too: accept the changes in Word first if nobody should read them.

### Tables from workbooks

- **Make a table from it…**, in a workbook's **⋯** menu, makes a [table](tables.md) from its first sheet. It asks where the table goes and what it is called. A formula comes across as what it came to. Each column's type is read from its values.
- **Export as Excel**, in a table's menu, makes a workbook of one sheet from it.
- Each is a new object that names the one it came from. The original does not change.
- [Sprout](sprout.md) can propose either, also from another sheet or a range of cells.
- [SQL](tables.md#sql) also reads each sheet of a workbook in place, without making a table.

## PDF

- **Pages** shows the PDF as your browser does. **Text** shows its words, page by page.
- The pages are there at once. The words are found by [search](search.md) once they have been read. Where none were, **Read its words** tries again.
- A scanned page has no words: CRAFT does not read text from pictures.
- A PDF is not edited. Upload a new version in its place.

## Parameters

A parameter is a named value with a unit, kept inside a document, such as Dry mass = 1250 kg. Texts, Word, Excel and PDF files, tables and notebooks can hold them. They live in **Details**, under **Parameters**, and the document itself never shows them.

- **Add parameter** takes a name, a value and a unit. The value is a number or words, and the unit may be left out. No two parameters in one document share a name.
- Whoever may edit the document changes a name, a value or a unit in place, and **Remove** takes one away. Whoever may only read it sees the list.
- **Defined here** lists the document's own parameters, each with the documents that link to it and its **Timeline**: a chart of its value over time, and each step in words, such as "changed from 1250 kg to 1350 kg by ben".
- **Referenced here** lists the links from the document's parts to the parameters of others, each current, stale or broken. Where a value changed, **Use** and the new value asks Sprout for a fix of the part here, and **Still right** keeps the link as it is.
- Each change is a version of the document. A restore brings old values back.
- A parameter can be [linked](spaces.md#links-and-tags) like any part. Renaming it leaves its links as they are; changing its value or unit makes them stale; removing it breaks them.
- **Parameters**, on the left, lists every parameter you can read, with its document, value, unit, last change and how many documents link to it. Filter it by words, sort it by name or by last change, and open a row to go to its document. It shows the first 200.
- Parameters are never drawn and never written into a downloaded file. An upload of a new version, a save in the editor and a table made from a workbook keep them.

## Downloading

**Download** gives the file as it was last saved. Your draft is not in it. Until the first file of an object is read, it gives that file as it came.

- A Word, Excel or PowerPoint file comes back as it was last saved.
- A PDF comes back exactly as it was uploaded.
- A table comes back as .csv or .tsv, a text with the ending it came with. For notebooks see [downloading a notebook](notebooks.md#files).
- Spaces, conversations and skills have no Download.

## Uploading a new version

**Upload a new version** takes a file of the same kind, edited elsewhere, and makes it the next version. What did not change stays the same piece, with its history. In a table, a column is matched by its name and a row by its values. A file that lacks a column a formula uses is not read in: remove the formula first.

The object then says what the file says. If someone saved a change after you downloaded the file and before you uploaded it, the upload replaces it. Their version is in the history, and **Restore** brings it back. What someone saves while the file waits to be read stays; where the file would change the same place it is not read in, and says so, and **Read it again** puts the file over their change.

Saves in the [CRAFT editor](#the-craft-editor) come back the same way, as a new version of the file.

When a second file is uploaded while the first waits, only the later one is read, and the job of the first says so. The same file uploaded again under the same ending, with no change saved since, adds nothing to the history.

In the code: files in and out (`app/files.py`), what reads a file (`app/readers.py`), how it lands (`app/importing.py`), writing Office files (`app/office.py`), tables from workbooks (`app/convert.py`), the CRAFT editor (`app/wopi.py`, `deploy/collabora.yaml`), parameters (`web/src/views/Params.jsx`), what each kind declares (`app/design`).
