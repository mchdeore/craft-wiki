# Spaces and objects

Everything in CRAFT is an object, and a space is an object that holds others. This page is about what is the same for all of them.

## What an object is

An object has four parts:

| Part | What it is |
|---|---|
| Content | The thing itself: the paragraphs, the rows, the cells, the slides |
| What people say about it | Its title, owner, who it is shared with, tags, a due date, and tags on its parts |
| What it says about itself | A few facts read from the content, such as the number of rows or pages. Nobody writes them. |
| Its meaning | Numbers made from its words, for [search by meaning](search.md#by-meaning) |

An object also has a version number, a history and an id. The id is used once and never changes. Two objects may have the same title. An object's title, description, tags and sharing are together at most 20,000 bytes: what is longer is content.

## Kinds

Each object has a kind, which is fixed when it is made.

| Kind | Called on screen | What it holds | Made by |
|---|---|---|---|
| space | Space | Other objects, spaces too, and the links drawn between them | **+ New space**, or **+ New**, **Space** |
| text | Document | Paragraphs | **+ New**, **Document**, or a file |
| table | Table (data) | Columns and rows | **+ New**, **Table (data)**, or a file |
| notebook | Notebook | Cells of code and of words | **+ New**, **Notebook**, or a file, a code file among them |
| docx | Word document | A Word file | **+ New**, **Word document**, or a file |
| xlsx | Spreadsheet | An Excel file | **+ New**, **Spreadsheet (Excel)**, or a file |
| pptx | Presentation | A PowerPoint file | A file only |
| pdf | PDF | A PDF and its text | A file |
| conversation | Conversation | Messages, and [Sprout's](sprout.md) answers | **+ New**, **Conversation with Sprout** |
| skill | Checklist (skill) | What [Sprout](sprout.md#skills) should do, its steps in order, and what it asks for when used | **+ New**, **More**, **Checklist for Sprout (skill)**, or **Save as skill** in a conversation |
| value | Value | One named number, with its unit and a note, and the places that quote it ([Sprout](sprout.md#values-and-their-uses)) | **+ New**, **Value** |

**+ New** puts what it makes in the space in front, else the one you used last, else your own **My files**; a new space with neither goes at the top, not in My files. Its first line, **Into:**, says where, and changes it. What it makes opens at once, called Untitled, and is renamed by clicking its title. There is no kind for code: a code file becomes a notebook. A PowerPoint file can be uploaded and opened, but **+ New** does not make one.

The library also has kinds for settings, emails, schedules and machines. They have no screen: opening one shows its details and history. No email is sent or received, and nothing starts a schedule.

## Spaces

- **Spaces**, on the left, shows the spaces you can read, as a tree. Open a space to see what it holds, as a list or as a map.
- An object can be in several spaces, or in none. One in none, such as a conversation started from Sprout's panel, is reached with Search or from your favourites. A space can be inside another.
- Putting an object in a space gives nobody access to it. Each object is shared by itself.
- A space you can read may hold things you cannot. The list leaves them out, and the map shows that something is there, with the note at its place if one was written.
- A space holds at most 500 objects.
- **List**, **Map** and **History** show what a space holds. In the list you can sort by name, and filter by name, kind or tag, a tag on a part of an object too. Tick rows, or use Shift and ⌘, to pick several: a bar then offers **Move**, **Tag**, **Share**, the bin and **Clear**. Drag rows to another space.
- Right-click, or **⋯**, for **Open in new tab**, **Rename**, **Move to…**, **Make a copy…**, **Make my working copy**, **Download**, **Add to favourites**, **Share…**, **Details** and **Move to bin**, as each applies.
- Drop files on a space, or use **Upload files**, to add them. See [documents](documents.md).
- **Add to favourites** lists an object under **Favourites** on the left, for you alone.
- Each row says how it stands, in a word with an icon: being read, not read, stale, approved, or waiting for you.

The map draws what a space holds, whole objects and parts of them, and the links between them.

- **Larger**, **Smaller** and **Fit** change its size; drag the map, or scroll, to move about.
- Whoever may edit the space can drag a node, or move it with the arrow keys, to place it. Only that node moves.
- Whoever may edit the space can **Put on…** an object or a part of one, and **Draw a link** between two: see [links](#links-and-tags).
- Each link is drawn one way, coloured by its type. A stale or broken link says so in words, beside an icon, and by its line. A legend says what each colour is.
- **List instead** shows the same as two tables: what it holds, and how each relates.

Each object open in front has an address of its own, ending in `#/` and its id, so back, forward and links work.

## Sharing

What you make is yours alone until you share it. Its owner shares it with **Share** in the top bar, or in **Details**, under **Share**. Picking a person shares at once, and **Undo** takes it back. Sharing a space can also share the things inside it that are yours to share. Others see the list with no controls, and **Copy link** gives the object's address.

| Level | Said on screen | What it allows |
|---|---|---|
| read | Can read | Open it, find it, see its history, download it, copy it, be told of its changes |
| organise | Can organise | Also its title, description, tags, tags on its parts and its params. The screens offer renaming and tags, not descriptions. |
| edit | Can edit | Also its content and its due date, restoring a version, the bin |
| approve | Can approve | Also marking it approved, or taking the mark off ([access](access.md#levels)) |
| owner | Owner | Also who it is shared with, and removing it for good |

- **Details** says what you may do with it, after **Your access**.
- Share with a person, with a role, or with **everyone**, which is everyone who can sign in. The library also takes a space's id there, for all who can read that space; the screens do not show the id.
- A name that does not exist is refused.
- An admin has every level on every object.
- The library checks your rights on every call. To someone who may not read an object, the answer is the same as if it did not exist.

Accounts and roles are on [accounts and access](access.md).

## Links and tags

A part of an object can be linked to another object, or to a part of one, and it can be tagged. A part is a paragraph, a row, a column, a cell, a page, a slide, a [parameter](documents.md#parameters) or the whole object.

- **Link or tag…** is in the bar of a text, a table or a PDF, in the menu of a column or a notebook cell, and in **Details**, under **Links**. It takes the part you last worked in, or the whole object. It tags the part, or puts it on a map so that its links are drawn there: your own **My graph** unless you pick another. My graph is made the first time you use it, and is yours alone.
- A link is drawn on the map of a space, from one part to another, one way, with a type, such as `derived from` or `satisfies`. The types already in use are offered first; only a new one is typed. Both ways is two links.
- Drawing a link needs edit on the space whose map holds it, and only read on what it links. Tagging a part needs organise on its object.
- A part that holds links or tags shows a chip beside it, which opens them. Following a link opens its other end as it was when it was linked, with **See current**.
- In **Details**, **Links** lists the tags on the object's parts, what links to it, and its relations. **Open the Relations view** draws it in the middle, what links to it on the left and what it links to on the right, up to three steps out.
- In a [table](tables.md), a column can hold tags, and **Tagged** shows the rows that hold one. [Search](search.md) finds by tag too.

### Stale and broken

Each end of a link remembers what its part said when it was linked.

- When the part changes, the link is **stale**: it may no longer be right. Whoever may edit the map can open the link and choose **Still right**, which links it to the part as it is now. At a parameter whose value changed, **Use** and the new value asks [Sprout](sprout.md) for a fix of the part that links to it instead: the link follows the new value once that fix is approved.
- When the part is removed, or its object is put in the bin, the link is **broken**. It mends itself if the part comes back.
- When a change makes a link on a map stale or broken, the map's owner is told in their [Inbox](notices.md), in plain words: who changed which part of which document, with the note of that change. They are not told of a change they made themselves.
- A fix that Sprout proposed and a person approved marks its links right again, so it sends the map's owner no needless notice. A change by anyone else still tells them.
- How each link stands is worked out each time it is read, and is never kept.

### What a reader sees

Nobody sees a link, a tag, a quote or an earlier end that they may not read: not on a map, in Details, in a history, in search, in SQL or in Sprout's answers. A map shows only that something is there.

## The history of a map

**History**, on a space, steps through the versions of its map with a slider, and lists the same steps in plain words, such as "ana linked Dry mass in Mass budget to paragraph 3 in Thermal report". The map is drawn as it was then, with what that step added marked new and what it removed drawn faded. Each link shows whether it was stale or broken at that time, and when each went stale. **Compare with now** marks the map as it is now against that version. **Restore this version** brings it back as a new version.

## Saving

There is no autosave in CRAFT's own screens: each save is a version, made when you say.

When you edit a text, a table, a notebook or a skill, you write a draft. It is kept in your own browser, for you and that object. Nobody else sees it, and it does not follow you to another browser.

- The top bar says **Saved**, or how many changes are not saved, with **Save** (⌘S). Save makes all of the draft one new version, with a note worked out from what changed. **Save with a note…** lets you write the note, and **Discard changes…** drops the draft.
- A draft is made of pieces: a paragraph, a cell, a row, a step. A save writes only what you changed in them.
- Others' changes show on your screen within a few seconds, around your draft. One request every few seconds asks what moved on everything you have open.
- Nothing is marked while you type. When you save or post, the draft goes over the object as it is then. What only you changed lands beside what others changed.
- If someone else changed a part you changed, nothing is sent. One screen lists each such part, yours beside theirs, with **Keep mine** or **Take theirs**, and then saves or posts again. Nothing is merged without you choosing. The other change stays in the history. A cell whose row or column someone else took away can only be theirs.
- A [parameter](documents.md#parameters) is not asked about this way: if someone else changed one you changed, theirs takes its place in your draft, and a message says so. Look at it, then save or post again.

### Posting one part

You can also send one part as a change that waits, instead of a version.

- In a paragraph, ⌘Enter posts it. In a table's cell or a parameter, Enter posts it. The button shows the exact change, such as "Dry mass: 1250 → 1310 kg", and that is its note.
- A cell's type and a parameter's number are checked first. A number that jumps far, or a unit that changes under the same number, is asked about.
- The part then shows "1 change waiting", with who posted it. Whoever may edit the object applies or declines it. An applied change is a version; a declined one stays in the list with why.
- **Changes**, in Details and on the rail, lists changes one line each, for a document, a space and what it holds, or all you own or watch. It filters by what, who, when and part, and marks what you have not read. A waiting change is applied with A and declined with D.
- Signing out with changes not saved asks first. They stay in that browser until you sign in there again.

Word, Excel and PowerPoint files are not drafted: in the [CRAFT editor](documents.md#the-craft-editor) you change your own copy, and **Post** makes it a version.

Some changes are not drafted and are made at once, each as a version: titles, tags, sharing, due dates, moves, the bin, parameters, links on a map, an uploaded file, a restore, a merge, changes in SQL, columns added, retyped or taken away, formulas added, removed or run, a message in a conversation, a proposal of Sprout's that you approve, and **Tell me about changes**. A renamed column is in the draft.

### How a file is kept

- An uploaded file is kept as its bytes, once, under its fingerprint. The same bytes sent twice are kept once.
- Reading a file into its object is a [job](notices.md#jobs). It shows under **Running** in the Inbox.
- Today one upload makes three versions in the object's history: the file sent, your asking to be told of its changes (with its name tidied, where the file's name needed it), and the file read.

## Versions and restore

- Every change is a version, with who made it, when, and a note that says why. **Details**, under **History**, lists them by day, the newest first. A version that changed only details, such as tags or sharing, says **Details only**. The editor's saves in one sitting are one row.
- A version opens read-only, with what it changed marked. **Compare with now** shows what changed since. **Restore this version** puts back its content. It is itself a new version, so nothing is lost. Title, tags and sharing stay as they are now.
- What is fixed once written, such as a message in a conversation, is not taken back by a restore. The screen then offers to make a copy of the old version.
- **Due date** in Details is a day that people set. The time of each change is the library's own and nobody can change it.
- Two things take history away. Removing an object for good takes all of it. An owner or admin can also join an object's early changes into one; the screens do not offer it.

## Copies

**Make a copy…** and **Make my working copy** both make a copy: an object of its own, owned by you, shared with nobody, that remembers what it was made from. You need only be able to read the original.

- **Make a copy…** puts it in a space you pick, called after the original with "(copy)".
- **Make my working copy** calls it after the original with "(ana's working copy)", with your own name, and puts it in your favourites.

A copy of a copy belongs to the copy it was made from. What you do in a copy changes nothing in the original.

A copy of a space holds the same objects, not copies of them. A space has no working copy and no merge in the screens.

## Sending a copy back

A merge brings what one side changed since the two last agreed into the other.

| Button | What it does | You need |
|---|---|---|
| **Review and send back…** | Lists each part that differs, mine beside the original's, with **Keep mine** or **Take original** for each. The copy first takes in what changed in the original. Then what is yours is posted to the original as one change, which waits there until someone applies it | edit on the copy and on the original; where you may not edit the original, it merges into the copy only |
| **Bring in the latest from the original** | Brings the original's changes to the copy | edit on the copy, read on the original |

- A notebook's outputs are not merged: each side keeps its own.
- A copy of a map merges from its original without the links whose ends the merger may not read.
- Only someone who may edit the copy sends it back. To let someone else do it, share it with them first.

## The bin

- **Move to the bin** needs edit. The object leaves lists and searches, and nothing else about it changes. Its owner is told.
- Putting a space in the bin, or removing it, leaves what it holds. Find those objects with Search or in another space.
- **Bin**, on the left, lists what you put there, and what others put there that you were told of. **Take out of the bin** brings it back.
- **Remove for good…** is for the owner or an admin, and only for what is in the bin. The object and its whole history go, and nothing in CRAFT brings them back. Copies made from it stay. Those it was shared with are told.

In the code: the rules every object follows (`app/design/envelope.json`), the library (`app/store.py`), copies and merges (`app/copies.py`), links and tags (`web/src/views/Links.jsx`, `web/src/views/Graph.jsx`), the history of a map (`web/src/views/GraphHistory.jsx`).
