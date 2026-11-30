# Inbox and jobs

CRAFT tells you about changes others make to what you care about, in your **Inbox**. Notices are shown in CRAFT only: no email is sent.

## Asking to be told

Press **Tell me about changes**, in an object's **Details**, or in the bar of a text or a value. You need only be able to read it. It then says **Telling you about changes**: press it again to stop.

Making a document (a text, a table, a notebook, a file or a value), uploading one, saving it or marking it approved turns it on for you, unless you once turned it on or off yourself: then your choice holds, in every browser. Opening one does not. Turning it on or off tells nobody.

## What you are told

| What happens | Who is told |
|---|---|
| An object changes: its content, title, tags, sharing or anything else | Those who asked to be told |
| A job on an object is asked for, such as a run or a formula, and when it ends | Those who asked to be told |
| An object is shared with someone anew | Those it is now shared with: the notice says "shared with you" |
| A change makes a link on a map stale or broken | The map's owner, unless they made the change, or it was a fix of Sprout's that marked its links right again ([links](spaces.md#stale-and-broken)) |
| A file you sent waits, and a later one is sent to the same object by someone else | You |
| A file you sent cannot be read | You, and whoever asked for it to be read, with why |
| A job of yours is cancelled by someone else | You |
| An object is put in the bin | Its owner, and those who asked to be told |
| An object's early history is joined into one change | Those whose changes are in it, and those who asked to be told |
| An object is removed for good | Those it was shared with, and those who asked to be told |

- You are not told of what you did yourself, but for one case: removing something shared with everyone or with a role you hold.
- The owner is not told when an admin removes their object for good, unless they asked to be told or it was shared with them as well.
- A notice of a removal shows the object's id, since the title went with the object.
- If you lose the right to read an object, you are no longer told of its changes.
- An object that is removed for good takes the earlier notices about it with it.

## Reading notices

**Inbox**, on the left, shows how many are unread. It lists notices by day, the newest first, and in each day by object. Each says in plain words who did what to which, such as "ben changed Mass budget" or "ana shared Thermal budget with you", with the note of the change and when.

- **For you** shows what was shared with you, what was approved, what another changed in what is yours, and what failed of yours, with what waits for you. **All**, **Unread** and **Running** show the rest: Running is the [jobs](#jobs) you started.
- Where one person did the same thing three times or more in a day, it is one row, such as "ana added 48 items to Tharsis Relay". **Show** opens it to each.
- A change that someone approved within a minute of making it is told of with the approval, as one notice.
- **Open the change** opens the object with that version shown in **Details**, under **History**.
- A notice that a link may be out of date names the part that changed, such as "ben changed Dry mass in Mass budget, so a link on My graph may be out of date", with **Open the graph**. Where the part is a parameter, it says its value then and now, with **Use** and the new value, and **Still right**.
- A notice is read when you press **Mark read** in its **⋯** menu, **Mark all read**, or one of its own buttons: **Open the graph**, **Open** on a job that failed, **Use** and the new value, or **Still right**. Opening the object some other way does not mark it read. Whether you read it is kept in the library, so it is the same in any browser. Where a role or everyone was told, your mark counts for you alone.
- The **Inbox** tab of the dock shows only what is about the object in front. **See everything** opens the whole Inbox.

**Home** lists what waits for you: fixes Sprout proposed that you may decide, what you approved that another changed since, and the stale values that the documents you have open use. Each has one button for the next step.

## Jobs

Some work takes a while and is done in the background: a notebook's run, a formula, adding or retyping a column, reading an uploaded file or a save of the CRAFT editor, an answer from Sprout, and reading an object's meaning for search.

- **Running**, in the Inbox, lists the jobs you started in this browser, the newest first. Each says its document, what it did in plain words, such as "Read the uploaded file" or "Ran the notebook", when, and how long it took where that was 10 seconds or more.
- Its state is one word beside an icon: **Waiting**, **Running**, with how far it is, **Done**, **Failed** or **Cancelled**. One that failed says why, and **Try again** asks for it again. A notebook run that stopped at a cell that failed says how many cells ran.
- File reads that ended well in under 10 seconds are folded away under **Show finished file reads**, so what is slow, running or failed stands out. **Clear finished** takes the finished ones off the list.
- **Cancel** stops one that is waiting or running. You can cancel your own jobs and any job on an object you own; an admin can cancel any.
- Jobs of several people take turns: the person with the fewest running goes next.
- A job has the rights of the person who asked for it, checked again when it saves. If you lose the right meanwhile, nothing is saved.
- A job that needs a [machine](machines.md) waits until there is one.
- Only you can read a job you asked for. Others see that something is being done to an object they can read, and by whom.
- The end of your own job is not a notice. It shows under Running and beside the object.

In the code: what a job is (`app/design/run.job.json`), the worker (`app/worker.py`), the Inbox and its jobs (`web/src/panels/Inbox.jsx`), notices in plain words (`web/src/library/notices.js`).
