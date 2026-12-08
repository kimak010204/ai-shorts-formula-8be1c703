#!/usr/bin/env python3
"""Best AI Shorts Formula - Lock Hook, Caption & Retention.

Writes the winning ultra-compressed formula (278 chars) to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt), then
validates the gate on read-back: UTF-8 text, 1-280 chars, non-blank.
Deterministic, offline, no network, no secrets.
"""

import os
import sys

FORMULA = (
    "HOOK 0-2s alarm 06:00, wallet up, 'My AI farmed while I slept?' "
    "loop=proof 25s. CAP w-by-w Anton bold white low-centre, yellow "
    "$/times=proof. RET 02:00/03:30/05:00 1 line ea, fail 15s, bal 24s, "
    "Q29s loops. TOOLS GPT-4o/ElevenLabs VO/CapCut 1.2x 9:16. SERIES "
    "same locks, new loop"
)


def main() -> int:
    # Fail fast if the formula ever drifts past the gate.
    if not (1 <= len(FORMULA) <= 280):
        print(f"FAIL: formula is {len(FORMULA)} chars, must be 1-280", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORMULA)
    with open(path, encoding="utf-8") as f:
        text = f.read()
    if not (1 <= len(text) <= 280):
        print(f"FAIL: entry is {len(text)} chars, must be 1-280", file=sys.stderr)
        return 1
    if not text.strip():
        print("FAIL: entry is blank", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("FAIL: entry must be a single line", file=sys.stderr)
        return 1
    print(f"entry.txt: {len(text)} chars")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
