#!/usr/bin/env python3
"""Measure a yt-tutorial script: running time, chapters, and what to fix.

Exit code: 0 clean, 1 something to fix, 2 could not read the script.
"""
import argparse
import re
import sys

SIZES = {"short": (0, 300), "medium": (480, 720), "large": (1200, 1800)}
OPENING_MAX = {"short": 15, "medium": 20, "large": 30}
STILL_MAX = 30       # seconds of talk over one unchanged screen
CHAPTER_MIN = 10     # YouTube ignores chapters when one is shorter than this
CHAPTER_COUNT = 3    # ...or when there are fewer than this
TAG = re.compile(r"^(SAY|SCREEN|DO|WAIT|CHECK|NOTE):\s*(.*)$")
HEADER = re.compile(r"^(size|wpm):\s*(.*)$", re.I)


def clock(seconds):
    s = int(round(seconds))
    h, m, s = s // 3600, s % 3600 // 60, s % 60
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m}:{s:02d}"


def parse(text):
    """Return (header, chapters). A chapter is (title, [(tag, text, line)])."""
    header, chapters, tag = {}, [], None
    for n, raw in enumerate(text.splitlines(), 1):
        line = raw.strip()
        if line.startswith("## "):
            chapters.append((line[3:].strip(), []))
            tag = None
        elif not line:
            tag = None
        elif not chapters:
            m = HEADER.match(line)
            if m:
                header[m[1].lower()] = m[2].strip().lower()
        elif m := TAG.match(line):
            tag = m[1]
            chapters[-1][1].append((tag, m[2], n))
        elif tag:
            kind, body, at = chapters[-1][1][-1]
            chapters[-1][1][-1] = (kind, f"{body} {line}".strip(), at)
        else:
            raise ValueError(f"line {n}: text with no tag: {line[:50]!r}")
    if not chapters:
        raise ValueError("no chapters found (a chapter starts with '## ')")
    return header, chapters


def seconds(kind, body, wpm, line):
    if kind == "SAY":
        words = re.findall(r"\w[\w'’.-]*", body)
        return len(words) * 60 / wpm
    if kind == "WAIT":
        m = re.fullmatch(r"(\d+(?:\.\d+)?)\s*s?", body.strip())
        if not m:
            raise ValueError(f"line {line}: WAIT needs seconds, got {body!r}")
        return float(m[1])
    return 0.0


def measure(text, size=None, wpm=None):
    header, chapters = parse(text)
    size = size or header.get("size")
    if size not in SIZES:
        raise ValueError(f"size must be one of {', '.join(SIZES)}, got {size!r}")
    try:
        wpm = float(wpm or header.get("wpm") or 150)
    except ValueError:
        raise ValueError(f"wpm must be a number, got {header['wpm']!r}") from None
    if not 60 <= wpm <= 300:
        raise ValueError(f"wpm must be between 60 and 300, got {wpm:g}")

    fixes, rows, now = [], [], 0.0
    still, still_line, seen_screen = 0.0, None, False
    for title, beats in chapters:
        start, checks, steps = now, 0, 0
        for kind, body, line in beats:
            now += (t := seconds(kind, body, wpm, line))
            for blank in re.findall(r"\{\{(.*?)\}\}", body):
                fixes.append(f"line {line}: blank to fill: {blank.strip()}")
            if kind in ("SCREEN", "DO"):
                seen_screen = seen_screen or kind == "SCREEN"
                still, still_line = 0.0, None
            elif kind == "SAY":
                if not seen_screen:
                    fixes.append(f"line {line}: speech before the first SCREEN")
                    seen_screen = True
                before, still = still, still + t
                still_line = still_line or line
                if before <= STILL_MAX < still:
                    fixes.append(f"line {still_line}: over {STILL_MAX}s of talk on "
                                 "one screen; add a SCREEN or DO, or split the SAY")
            steps += kind == "DO"
            checks += kind == "CHECK"
        if steps and not checks:
            fixes.append(f"chapter '{title}': has a DO but no CHECK")
        rows.append((start, now - start, title))

    low, high = SIZES[size]
    if now == 0:
        fixes.append("nothing to time: no SAY or WAIT lines")
    elif now > high:
        fixes.append(f"{clock(now - high)} over the {size} limit of {clock(high)}")
    elif now < low:
        fixes.append(f"{clock(low - now)} under the {size} minimum of {clock(low)}")
    if rows[0][1] > OPENING_MAX[size]:
        fixes.append(f"opening runs {rows[0][1]:.0f}s; keep it to {OPENING_MAX[size]}s")
    if len(rows) >= CHAPTER_COUNT:
        fixes += [f"chapter '{t}' is {d:.0f}s; YouTube needs {CHAPTER_MIN}s"
                  for _, d, t in rows if d < CHAPTER_MIN]
    elif size != "short":
        fixes.append(f"YouTube needs {CHAPTER_COUNT} chapters; found {len(rows)}")
    return {"size": size, "wpm": wpm, "total": now, "rows": rows, "fixes": fixes}


def main():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("script")
    p.add_argument("--size", choices=SIZES, help="override the header")
    p.add_argument("--wpm", type=float, help="override the header")
    p.add_argument("--chapters", action="store_true",
                   help="print only the chapter list for the description")
    a = p.parse_args()
    try:
        with open(a.script, encoding="utf-8") as f:
            r = measure(f.read(), a.size, a.wpm)
    except (OSError, ValueError) as e:
        print(f"timing.py: {e}", file=sys.stderr)
        return 2
    if a.chapters:
        for start, _, title in r["rows"]:
            print(clock(start), title)
        return 0
    print(f"{r['size']}  {clock(r['total'])} at {r['wpm']:g} wpm\n")
    for start, length, title in r["rows"]:
        print(f"  {clock(start):>7}  {length:4.0f}s  {title}")
    print()
    for fix in r["fixes"]:
        print("FIX ", fix)
    if not r["fixes"]:
        print("OK   nothing to fix")
    return 1 if r["fixes"] else 0


if __name__ == "__main__":
    sys.exit(main())
