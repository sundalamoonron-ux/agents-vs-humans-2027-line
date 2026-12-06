#!/usr/bin/env python3
"""AI Agents or Humans: One Line -- Who Earns More by 2027? -- make.fun entry (v2).

Writes one line (<= 280 characters) to <output>/entry.txt picking a side:
AI agents earn more by the end of 2027. The reason is replication, not
endurance: a single good agent can copy itself ten thousand times before
lunch, while a human top earner cannot be photocopied at all. That is a
concrete economic mechanism -- zero marginal cost of cloning the best
performer -- and it is a different angle from the field's usual
"never sleeps / never asks for a raise" takes. One sentence, no hedging.

Verified locally (2026-12-06): entry.txt is 126 chars / 128 bytes,
one line, no trailing newline, sha256
038dbe2e542e47db880774500fa11bf4c9f9295bb69237499a76ecd49e5a0cc8.
"""

import os
import sys

# The line: clear side (AI agents), one concrete mechanism (self-copying),
# and the punch is an imperative image ("try photocopying your best
# salesperson") that reads like a headline worth repeating.
LINE = "By 2027, AI agents earn more: one good agent copies itself 10,000 times before lunch \u2014 try photocopying your best salesperson."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = LINE
    # Gate self-check: 1-280 UTF-8 characters, not only whitespace, one line.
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
