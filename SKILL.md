---
name: yt-tutorial
description: Write a YouTube tutorial - researched outline, two-track script (what you say, what is on screen), measured running time, and the recording and upload package. Use when the user types /yt-tutorial, wants a tutorial, how-to or walkthrough video written, asks for tutorial topic ideas, or wants an existing tutorial script fixed or resized.
---

# yt-tutorial

Turns a topic into a tutorial the user can record. SKILL_DIR is the folder holding this file.

| Size | Running time | Promise |
|---|---|---|
| `short` | up to 5 min | one task, one result |
| `medium` | 8-12 min | one full workflow, with its common mistakes |
| `large` | 20-30 min | one finished project, in checkpoints |

Every tutorial has one **promise**: what the viewer will have working at the end. Anything that does not serve the promise is another video.

Entry points:
- **A topic**: start at step 1.
- **"Ideas"**: read the profile, search for what people in the niche are asking how to do, and list 10 topics, each with its promise, a size and a link showing the demand. Stop for the user to pick.
- **An existing script**: convert it to the script format, run `timing.py`, then fix or resize it from step 4. Resizing changes the promise, not just the word count: get a new outline approved first.

## 1. Profile

Read `~/.claude/yt-tutorial/profile.md`. If it is missing, copy `templates/profile.md` there and ask for channel topic, viewer, recording setup, and one video or transcript that sounds like the user. Leave unanswered fields blank and carry on.

Done when you know who is watching and how it will be recorded.

## 2. Brief

Settle the promise, the size, and what the viewer needs before starting. Infer what you can from the topic; ask one question only when two readings would give different videos. With no size given, recommend one: the smallest size that can keep the promise.

Create `<output folder from the profile>/<slug>/`. Every file below goes there.

## 3. Research

Tools change faster than memory, so work from pages opened today. Write `research.md`:
- **Steps**: every step from start to promise, each with a source URL and the exact button, menu or command name. Official docs first.
- **Versions and prices**: version, plan and cost the steps rely on, with the date checked.
- **Failures**: where people get stuck, from issues, forums and comments, with the fix.
- **Existing videos**: 3-5 top tutorials on this topic and what they leave out or get wrong. That gap is the angle.

Run the command-line steps yourself in a scratch folder when they are free and safe. Mark every step `TESTED` or `UNTESTED`; an untested step goes on the dry-run list in step 6.

Done when every step has a source and a mark.

## 4. Outline - stop for approval

Read `reference/formats.md` and use the shape for the chosen size. Show the user:
- the promise, size and angle
- three openings, each built on a different idea
- the chapters, one line each, with a target time
- what was left out
- every number or story needed from them

**Stop.** Write the script only after the user approves the outline.

## 5. Script

Write `script.md` in the script format from `reference/formats.md`. While writing:
- **Show, then explain.** The viewer sees the result working within the first 30 seconds.
- **Say what the screen cannot**: why this option, what would go wrong, what to look for. The screen already shows the click.
- **Name the target exactly** as it appears on screen: "click Create key", as research.md has it.
- **Confirm each step**: after it, show what the viewer should see if it worked.
- **Speak it**: contractions, short sentences, terms defined the first time they are used.
- **Facts come from research.md; experience comes from the user.** Results, opinions and stories the user has not given become `{{what is needed}}` blanks.
- **One ask, at the end**, tied to the promise.

Then measure it:

```bash
python3 SKILL_DIR/timing.py script.md            # uses the size and pace in the file header
python3 SKILL_DIR/timing.py script.md --chapters # chapter list for the description
```

Run the spoken lines through the `human-touch` skill if it is installed, then measure again.

Done when `timing.py` reports no FIX lines, apart from blanks only the user can fill. Show the script with those blanks listed first, and apply edits until the user is happy.

## 6. Package

Read `reference/package.md` and write `package.md`: titles, thumbnail, description with chapters, dry-run list, recording checklist, pinned comment.

Finish with the folder path, the measured time, the untested steps and the open blanks. The user records and uploads; this skill ends at the package.
