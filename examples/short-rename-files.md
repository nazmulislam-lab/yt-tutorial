# Rename hundreds of files with one command
size: short
wpm: 150

## The result
SCREEN: A folder of files named "field photo 1.txt", "field photo 2.txt". One command runs. Every space is now an underscore.
SAY: Every file in this folder just got renamed at once. By the end of this video you'll be able to do it safely.
WAIT: 2

## What you need
SCREEN: Terminal with a large font, on Linux.
SAY: You need Linux and a Bash terminal. That's it, there's nothing to install. We'll practise on fake files, so your real ones stay out of this.

## Make practice files
DO: Type `mkdir practice && cd practice` and press Enter.
SAY: First, make a practice folder and move into it.
WAIT: 3

DO: Type `touch "field photo "{1..5}.txt` and press Enter, then `ls`.
SAY: Now make five empty files. The curly braces count from one to five, so you type the name once.
WAIT: 4
CHECK: `ls` shows five files, "field photo 1.txt" to "field photo 5.txt".

## Preview the change
DO: Type `for f in *" "*; do echo mv -n -- "$f" "${f// /_}"; done` and press Enter.
SAY: This goes through every file with a space in its name. The part in the second pair of quotes swaps each space for an underscore. And the word echo is your safety net. It prints each rename without doing it.
WAIT: 6
CHECK: Five lines starting with `mv -n`, and `ls` still shows the old names.

## Run it
DO: Press the up arrow, delete the word `echo`, press Enter, then type `ls`.
SAY: If the preview looks right, bring the command back and delete echo. Now it's real.
WAIT: 5
CHECK: `ls` shows field_photo_1.txt to field_photo_5.txt.

## The one mistake
SCREEN: The command again, with `-n` highlighted.
SAY: Here's how people lose files. If two names turn into the same name, a plain move can overwrite the first file with the second. The dash n stops that. It refuses to replace a file that already exists, so keep it in.

## Close
SCREEN: The clean folder, with the command large on screen.
SAY: So, preview with echo, check the list, then take echo out. The full command is in the description. Which files are you going to clean up first? Tell me in the comments.
