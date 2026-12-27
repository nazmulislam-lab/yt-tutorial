# Formats

## Script format

`timing.py` reads this layout. One `##` heading per chapter; blank line between beats.

```
# Rename 200 files with one command
size: short
wpm: 150

## The result
SCREEN: Folder of messy file names. Command runs. Every name is clean.
SAY: Two hundred files, renamed in one second. Here's the command.

## Try it safely
SCREEN: Terminal, font enlarged, inside the copied folder.
DO: Type `rename -n 's/ /_/g' *` and press Enter.
SAY: The n means dry run, so nothing changes yet.
WAIT: 4
CHECK: The terminal lists old and new names.
```

| Line | Meaning | Counts toward time |
|---|---|---|
| `SAY:` | spoken words | words / wpm |
| `SCREEN:` | what the viewer sees | no |
| `DO:` | what the presenter clicks or types | no, it happens under the SAY |
| `WAIT:` | seconds of silence: typing, loading, letting a result land | yes |
| `CHECK:` | what proves the step worked | no |
| `NOTE:` | note for recording or editing | no |

`SAY:` may run over several lines. Set `wpm` from the profile, or 150. Cut long loading in the edit: `WAIT` holds the seconds left in the final video.

## Short: up to 5 minutes

1. **The result** (up to 15s): the finished thing on screen, and the promise.
2. **What you need** (up to 15s): only what would stop someone from starting.
3. **The steps**: 3-5, each with a CHECK.
4. **The one mistake**: the failure from research.md most viewers will hit.
5. **Close** (up to 20s): the result again, one ask.

## Medium: 8-12 minutes

1. **The result** (up to 20s): the workflow running start to finish.
2. **The map** (up to 40s): the stages, what is needed, and who should skip this.
3. **3-5 stages**: each opens with what it adds, runs its steps, ends on a CHECK.
4. **What goes wrong**: 2-3 failures, each shown broken and then fixed.
5. **Make it yours**: one change that adapts the workflow to the viewer's case.
6. **Close** (up to 30s).

## Large: 20-30 minutes

1. **The result** (up to 30s): a tour of the finished project.
2. **The map** (up to 90s): the parts, how they connect, what is needed, where the files are.
3. **5-8 checkpoints**: each leaves something that runs. Open with the problem the last checkpoint left, build the smallest fix, run it, end on a CHECK. Someone returning tomorrow can restart from any checkpoint.
4. **Break it**: cause one real failure on purpose and debug it out loud.
5. **Where next** (up to 60s): one extension, and the limits of what was built.
6. **Close** (up to 30s).

Put the first working result within 5 minutes. Recap in one sentence at each checkpoint, since many viewers arrive by chapter link.

## Openings

- **Finished thing**: show it working, say how long it takes to build.
- **Pain**: the slow way on screen, then the fast way.
- **Wrong default**: what most tutorials tell you to do, and what it breaks.
- **Stakes**: the mistake that costs time, money or data, and the setup that prevents it.
- **Question**: the exact question people type into search, answered in one line, then proved.
