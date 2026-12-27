#!/usr/bin/env python3
"""Scan Markdown or text drafts for common AI-writing clichés, tells, and em-dash overuse."""

import argparse
import re
from pathlib import Path

TELLS = [
    ("delve", r"\bdelv(?:e|es|ed|ing)\b", "Stock AI verb — swap for 'look at' or 'test'."),
    ("landscape", r"\bdigital landscape\b|\bfast-paced\b", "Staged cliché opener — start with the concrete fact."),
    ("tapestry", r"\btapestry\b", "Overused AI metaphor."),
    ("game-changing", r"\bgame-changing\b|\brevolutionary\b", "Inflated claim — use measurable specifics."),
    ("filler", r"\bit is important to note that\b", "Empty filler — delete it."),
    ("transition", r"\b(?:furthermore|moreover|additionally)\b", "Robotic formal transition."),
    ("buzzwords", r"\b(?:leverage|synergy|seamless|holistic)\b", "Corporate buzzword stacking."),
    ("not_x_but_y", r"\bnot just\b.{0,40}\b(?:it's|but)\b", "Formulaic 'not just X, it's Y' contrast."),
]


def main() -> int:
    parser = argparse.ArgumentParser(description="Lint drafts for common AI writing clichés.")
    parser.add_argument("file", type=Path, help="Path to .md or .txt file")
    args = parser.parse_args()

    text = args.file.read_text(encoding="utf-8")
    hits = []
    for label, pattern, advice in TELLS:
        for m in re.finditer(pattern, text, flags=re.IGNORECASE):
            hits.append((label, m.group(0), advice))

    em_dashes = text.count("—")
    print(f"AI-Tell Scan: {args.file}")
    print(f"Em-dashes (—): {em_dashes} | Cliché hits: {len(hits)}")
    print("-" * 56)
    for label, phrase, advice in hits:
        print(f"[{label}] '{phrase}' -> {advice}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
