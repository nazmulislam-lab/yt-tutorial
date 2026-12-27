# yt-tutorial

A Claude Code skill that writes YouTube tutorials you can record: a researched outline, a script that pairs what you say with what's on screen, a measured running time, and everything you need for the upload.

| Size | Running time | Good for |
|---|---|---|
| short | up to 5 min | one task, one result |
| medium | 8-12 min | a full workflow, with its common mistakes |
| large | 20-30 min | a complete project, in checkpoints |

## Install

```bash
git clone https://github.com/nazmulislam-lab/yt-tutorial.git ~/.claude/skills/yt-tutorial
```

Start a new Claude Code session afterwards. You need Python 3.8 or newer; there are no packages to install.

## Use

```
/yt-tutorial how to search papers with an AI tool, medium
/yt-tutorial ideas
/yt-tutorial fix this script: my-script.md
```

1. It reads your profile (or helps you start one).
2. It researches the steps from current docs and marks each one tested or untested.
3. It shows you an outline and **waits for your approval**.
4. It writes the script and measures it.
5. It writes titles, thumbnail ideas, the description with chapters, a dry-run list and a recording checklist.

It won't make up your results or stories. Where one is needed, the script has a `{{blank}}` for you to fill. It doesn't record, edit or upload.

## The timing checker

```bash
python3 timing.py examples/short-rename-files.md
```

It adds up speaking time and pauses, then flags a script that misses its size, a slow opening, more than 30 seconds of talk over one screen, steps with no visible proof they worked, blanks, and chapters too short for YouTube. Set your own pace with `wpm:` in the script or `--wpm`.

The limits for openings and still screens are rules of thumb. Change them at the top of `timing.py`.

## Your profile

Your channel, voice and recording setup live in `~/.claude/yt-tutorial/profile.md`, outside this repo.

## Tests

```bash
python3 -m unittest discover tests
```

## Credit

Inspired by `script-writer` in [ailabs-393/ai-labs-claude-skills](https://github.com/ailabs-393/ai-labs-claude-skills) (MIT). Released under the MIT License.
