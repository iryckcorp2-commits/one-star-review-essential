#!/usr/bin/env python3
"""one-star-review-essential: write the bounty entry to entry.txt.

Bounty: One-Star Review of Something Essential
(u-0xb3e689-one-star-review-of-something-essential-c7234629).
Deterministic, standard library only, no network.
"""
import os

ENTRY_PARTS = [
    "One star. The sun rises on time every day ",
    "and still refuses to take requests.",
]  # 77 chars total, one line, no trailing newline on write

LIMIT = 160


def build_entry():
    return "".join(ENTRY_PARTS)


def main():
    entry = build_entry()
    if not entry or "\n" in entry or len(entry) > LIMIT:
        raise SystemExit("entry invalid: must be one non-empty line within limit")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
