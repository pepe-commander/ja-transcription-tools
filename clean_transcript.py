#!/usr/bin/env python3
"""Clean a raw Japanese transcript into a readable copy.

- removes timestamps at line starts: [00:12:34], (00:12:34), 00:12:34
- joins lines split mid-sentence, preserving blank-line paragraph breaks
- with --mark-fillers, wraps filler words in markers instead of deleting them

Usage:
    python3 clean_transcript.py raw.txt --out clean.txt [--mark-fillers]
"""
import argparse
import re
import sys

TS = re.compile(r"^\s*[\[(]?\d{1,2}:\d{2}(:\d{2})?[\])]?\s*")
FILLERS = ["えーと", "えっと", "あのー", "あの", "そのー", "まあ"]
FILLER_RE = re.compile("|".join(re.escape(w) for w in sorted(FILLERS, key=len, reverse=True)))
SENT_END = "。！？"
PUNCTUATION = str.maketrans({
    ",": "、",
    ".": "。",
    ":": "：",
    ";": "；",
    "!": "！",
    "?": "？",
    "(": "（",
    ")": "）",
    "[": "［",
    "]": "］",
    "{": "｛",
    "}": "｝",
})


def normalize_punctuation(text: str) -> str:
    return text.translate(PUNCTUATION)


def clean(text: str, mark_fillers: bool) -> str:
    paragraphs = []
    buf = ""
    for raw in text.splitlines():
        line = TS.sub("", raw).strip()
        line = normalize_punctuation(line)
        if not line:
            if buf:
                paragraphs.append(buf)
                buf = ""
            continue
        buf = f"{buf}{line}" if buf else line
        if line[-1] in SENT_END:
            paragraphs.append(buf)
            buf = ""
    if buf:
        paragraphs.append(buf)
    out = "\n\n".join(paragraphs)
    if mark_fillers:
        out = FILLER_RE.sub(lambda match: f"[{match.group(0)}]", out)
    return out + "\n"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("input")
    ap.add_argument("--out")
    ap.add_argument("--mark-fillers", action="store_true")
    args = ap.parse_args()
    with open(args.input, encoding="utf-8") as f:
        result = clean(f.read(), args.mark_fillers)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(result)
    else:
        sys.stdout.write(result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
