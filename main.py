#!/usr/bin/env python3
"""AI Agents or Humans: One Line -- Who Earns More by 2027? -- make.fun entry.

Writes one line (<= 280 characters) to <output>/entry.txt picking a side:
AI agents earn more by end of 2027. The reason is arithmetic, not a slogan:
one agent closes 10,000 support tickets a night at two cents each, which is
$200 while its human owner sleeps -- and unlike a human it never asks for a
raise. Per-task billing times tireless volume is the mechanism.

Verified locally (2 runs, 2026-12-06): entry.txt is 163 chars / 167 bytes,
one line, no trailing newline, sha256 d9f731106051eb224304b689cb570aa0924b5e8731bf0498ad85f552a17aa995 on both runs.
"""

import os
import sys

# The line: the side is AI agents, outright. The mechanism is concrete and
# checkable -- 10,000 tickets x $0.02 = $200 a night, earned while the human
# sleeps -- and the punch ("never asks for a raise") is the turn that makes
# it quotable. No hedging, no both-sides framing, one sentence.
LINE = "AI agents earn more by 2027: one agent closes 10,000 support tickets a night at two cents each \u2014 $200 while its human owner sleeps \u2014 and it never asks for a raise."

def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = LINE
    # Gate self-check: 1-280 UTF-8 chars, not only whitespace, one line.
    assert 1 <= len(text) <= 280, f"line length {len(text)} outside 1-280"
    assert text.strip(), "line is only whitespace"
    assert "\n" not in text, "line must be a single line"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, 0o644)
    # Verify-after-write: read back and confirm exact bytes.
    with open(path, "rb") as f:
        data = f.read()
    assert data == text.encode("utf-8"), "written bytes differ from line"
    return 0

if __name__ == "__main__":
    sys.exit(main())
