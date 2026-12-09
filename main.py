#!/usr/bin/env python3
"""The One-Sentence Debugging Rule.

Writes a single debugging rule (one sentence, <= 200 characters) to
<MAKEFUN_OUTPUT_DIR>/entry.txt. Deterministic, stdlib only, no network.
"""

import os

RULE = (
    "Silent failure: search the repo for `except Exception: pass` with "
    "ripgrep (`rg -n 'except.*:\\s*pass'`) and replace each hit with a "
    "logged raise before rerunning the failing job."
)

MAX_CHARS = 200


def validate_rule(rule):
    """Gate: one sentence, 1-200 chars, UTF-8, not only whitespace."""
    stripped = rule.strip()
    if not stripped:
        raise ValueError("rule must not be empty or only whitespace")
    if len(stripped) > MAX_CHARS:
        raise ValueError(
            "rule is %d chars, over the %d-char limit" % (len(stripped), MAX_CHARS)
        )
    import re

    terminators = re.findall(r"[.!?](?:\s|$)", stripped)
    if len(terminators) != 1:
        raise ValueError("rule must be exactly one sentence")
    return stripped


def write_entry(output_dir, rule):
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(rule + "\n")
    return path


def main():
    rule = validate_rule(RULE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(output_dir, rule)


if __name__ == "__main__":
    main()
