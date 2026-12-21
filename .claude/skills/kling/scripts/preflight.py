#!/usr/bin/env python3
"""Check a Kling 4.5 shot prompt before you pay for a take.

Usage:
  python3 preflight.py prompt.txt --seconds 12 [--refs 4] [--limit 30000] [--wps 2.0]

It checks:
  1. Length of the prompt against the character limit.
  2. The timed shot list: no gaps, no overlaps, ends on --seconds.
  3. Speech: words per second for each timed line (default limit 2.0).
  4. Reference tags: each <<<image_N>>> is 1..--refs, and each one is explained.
  5. The needed parts are there (LOOK, STORY RULES, STATE NOW, STAGING, SHOTS, SOUND, LOCKS).
  6. A spoken line that shows two times.
Exit code 0 = PASS, 1 = FAIL. Warnings do not fail the check.
"""
import argparse
import re
import sys

TIMED = re.compile(r"^\s*(\d+(?:\.\d+)?)\s*(?:to|-|\u2013)\s*(\d+(?:\.\d+)?)\s*s\b[.:]?\s*(.*)$", re.I)
QUOTE = re.compile(r"[\"“]([^\"”]{2,})[\"”]")
TAG = re.compile(r"<<<image_(\d+)>>>")
PARTS = ["LOOK", "STORY RULES", "STATE NOW", "STAGING", "SHOTS", "SOUND", "LOCKS"]


def main():
    ap = argparse.ArgumentParser(description="Check a Kling 4.5 shot prompt before a paid take.")
    ap.add_argument("prompt", help="text file with one prompt")
    ap.add_argument("--seconds", type=float, required=True, help="length of the take in seconds")
    ap.add_argument("--refs", type=int, default=0, help="number of reference pictures you will send")
    ap.add_argument("--limit", type=int, default=30000, help="character limit of the model")
    ap.add_argument("--wps", type=float, default=2.0, help="spoken words per second allowed")
    a = ap.parse_args()

    text = open(a.prompt, encoding="utf-8").read()
    fails, warns = [], []

    n = len(text)
    if n > a.limit:
        fails.append(f"prompt is {n} characters, limit is {a.limit}")

    for part in PARTS:
        if not re.search(rf"^\s*{re.escape(part)}\b", text, re.M):
            warns.append(f"part missing: {part}")

    shots, lines_seen = [], {}
    for line in text.splitlines():
        m = TIMED.match(line)
        if not m:
            continue
        start, end, rest = float(m.group(1)), float(m.group(2)), m.group(3)
        shots.append((start, end))
        if end <= start:
            fails.append(f"{start:g} to {end:g} s: end is not after start")
            continue
        words = sum(len(q.split()) for q in QUOTE.findall(rest))
        if words and words / (end - start) > a.wps:
            fails.append(f"{start:g} to {end:g} s: {words} spoken words in {end - start:g} s "
                         f"(limit {a.wps:g} per second). Cut words or give the line more time.")
        for q in QUOTE.findall(rest):
            key = q.strip().lower()
            lines_seen[key] = lines_seen.get(key, 0) + 1

    if not shots:
        fails.append('no timed lines found. Write each as "0.0 to 2.5 s. ..."')
    else:
        if abs(shots[0][0]) > 0.01:
            fails.append(f"first timed line starts at {shots[0][0]:g} s, not 0")
        for (s1, e1), (s2, e2) in zip(shots, shots[1:]):
            if s2 - e1 > 0.01:
                fails.append(f"gap: {e1:g} s to {s2:g} s has no shot")
            elif e1 - s2 > 0.01:
                fails.append(f"overlap: a shot ends at {e1:g} s, the next starts at {s2:g} s")
        if abs(shots[-1][1] - a.seconds) > 0.01:
            fails.append(f"last timed line ends at {shots[-1][1]:g} s, the take is {a.seconds:g} s")
        long_ones = [f"{s:g} to {e:g}" for s, e in shots if e - s > 7]
        if long_ones:
            warns.append("longer than 7 s with one camera idea: " + ", ".join(long_ones))

    for q, c in lines_seen.items():
        if c > 1:
            warns.append(f'spoken line written {c} times: "{q[:50]}"')

    tags = sorted({int(t) for t in TAG.findall(text)})
    for t in tags:
        if t < 1 or t > max(a.refs, 0):
            fails.append(f"<<<image_{t}>>> is used, but you send {a.refs} reference picture(s)")
        if not re.search(rf"<<<image_{t}>>>\s+is\b", text):
            warns.append(f"<<<image_{t}>>> is never explained. Write: <<<image_{t}>>> is ...")
    for t in range(1, a.refs + 1):
        if t not in tags:
            warns.append(f"reference picture {t} is sent but the prompt never names <<<image_{t}>>>")
    if a.refs > 10:
        fails.append("more than 10 reference pictures")
    if not re.search(r"no music", text, re.I):
        warns.append('the prompt never says "No music"')

    print(f"characters: {n} / {a.limit}    timed lines: {len(shots)}    reference tags: {tags or 'none'}")
    for w in warns:
        print("WARN  " + w)
    for f in fails:
        print("FAIL  " + f)
    print("PASS" if not fails else f"FAIL ({len(fails)})")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
