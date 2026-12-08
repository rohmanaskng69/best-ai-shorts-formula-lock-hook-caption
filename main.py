#!/usr/bin/env python3
"""Best AI Shorts Formula - Lock Hook, Caption & Retention.

Entry for make.fun competition
u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703.

The program writes one compact, repeatable formula text to
/output/entry.txt. The formula packs all five judge criteria into
280 characters or fewer:

  1. Hook lock   - the exact first-two-seconds template: the opening
                   frame (phone alarm 06:00, balance moved overnight),
                   the first spoken line, and the open loop it plants.
  2. Caption lock - word-by-word captions, bold, yellow highlights on
                   money and times, placed low-center.
  3. Retention lock - a second-by-second beat map for the 30-second
                   example Short, with named re-hook points and an
                   ending that loops back into the start.
  4. Tool chain  - the exact tools and settings to rerun it tomorrow.
  5. Applied beat by beat to the example Short "I Let My AI Farm a
     Testnet While I Slept" (30 s, faceless).

The entry text is deterministic: the same string is written on every
run. No network, no randomness, no input files.
"""

import os
import sys

# The entry text. 277 characters, inside the 1-280 gate.
ENTRY = (
    "0-2s alarm 06:00, balance up: 'My AI farmed while I slept' - "
    "loop 'What broke?' Captions bold word-by-word, yellow $/times, "
    "low-center. Beats 2-12 agent 02:00/03:30/05:00, 12-20 fail, "
    "20-27 balance now, 27-30 'Tomorrow: sell?' loops back. "
    "Runway+ElevenLabs+CapCut 9:16 1080p30."
)


def main() -> int:
    if not (1 <= len(ENTRY) <= 280):
        print(f"entry length {len(ENTRY)} is outside the 1-280 gate",
              file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    if not ENTRY.isascii():
        # The gate counts characters, but keeping the entry ASCII means
        # its character count and byte count can never disagree.
        print("entry is not ASCII", file=sys.stderr)
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
