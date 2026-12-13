# Decisions

The design choices and owner decisions behind CRAFT, oldest first. Each topic page says what CRAFT does now; this page says why.

## Before the demo plan

- **2026-11-30.** Office files open in the CRAFT editor. The desktop app keeps one view for each kind of work.
- **2026-12-03 to 2026-12-04.** React and Mantine provide the frame and kit. AG Grid Community handles tables, React Flow handles maps and Tiptap handles writing. Readers see the read-only actions open to them. Sharing applies at once, within rights.
- **2026-12-04.** Only Jupyter notebooks run. Run outputs are temporary. Code, notes and inputs are saved so an analysis can be repeated.
- **2026-12-05.** A comment share can post tracked changes or comments from a locked review.
- **2026-12-06.** Start with the engineer and finance workflows. Keep a desktop design library that generates wiki pages. Keep development seed content outside the code repository.

## Demo v4

Decided on Dec 12 and 13, so the Dec 18 demo and the work after it follow one plan.

- **The story.** Three linked scenes on the made-up program Kestrel, about 15 minutes: an engineer proves a payload margin, a planner turns it into a controlled schedule change, and a cost manager carries it into the budget for a director who approves.
- **Real formats.** Data lives in Excel, SQL tables, Word, PDF and notebooks, never in plain text files; a Sprout skill is the one exception. Missing data is a blank cell.
- **Power and ease in every clip.** Above all, reaching a conclusion from data and reasoning. Examples anyone can follow; the app as friendly as possible to people who do not write code.
- **Graph.** Tags on cards without a click; lines that face their target, never cross a card, and never hide behind labels. The Graph is a full second way to work. See [Graph](graph.md).
- **SQL tables** carry their own type label, like every other kind.
- **Values.** One address and one route that are both the link and the code path; references pinned to a Version, so documents never change on their own; autocomplete; copy as a reference or as a number with its source. See [values](values.md).
- **Sprout** is a convenience. Every edit it makes is a previewed Draft a person accepts. In the demo, Sprout turns an engineer's maths into code he checks, and runs a vendor check for the planner that asks him when unsure and ends in tracked changes he reviews. See [Sprout skills](sprout-skills.md).
- **Seal** (Dec 12). A seal pins one Version as a stage's record; new work goes on as the next Version. Only the owner of that Version unseals, with a reason.
- **Video.** The action fills the frame; captions name the benefit, never cover the action, and never call a staged feature shipped. Every view is kept as a still for the [app gallery](gallery.md).
- **Accountability and working together are the point.** Everything is pinned, logged and reversible.

## Still open

Each has a default that holds until the owner decides.

| Open decision | Default |
|---|---|
| How Seal and Approve fit: fold Seal into Approve as "Approve and lock as baseline", rename it Baseline, or keep both | Keep both: Approve is one person's sign-off; Seal records what a review saw |
| One chip for both: "v2 · Approved by Grace · Sealed for PDR" | Yes |
| Who may unseal: only the sealer or an approver, with a reason | The Dec 12 rule: only the owner of that Version, with a reason |
| When Seal is offered | Only after a Version is posted and approved |
| Whether the Version-only seal is built for Dec 18 | Only if the Seal choices above settle by Dec 14 |
| Polish and re-record all three scenes by Dec 17, or the most visible fixes only | Most visible fixes first, on fixed dates |
| Which cut is sent: with captions, or action only | Both from one timeline; send the captioned cut |
| What a new reference pins to | The Version picked, normally the newest posted |
| One read-only web address for every value | Yes, after the Dec 18 must-haves |

The [roadmap](roadmap.md#demo-v4) lists what these decisions add.
