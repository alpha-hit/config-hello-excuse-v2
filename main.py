"""Funniest one-line excuse for a 400-line config that prints Hello World.

Round-2 entry. The round-1 prod-safety angle ("the rest proves it can't
reach prod first") landed near the bottom, so this pass tried three fresh
angles, drafted here in-session:

Candidate A (retries / timeout):
  "Line 399 prints 'Hello, World'; lines 1-398 are retry_backoff, a
  circuit breaker, and a 30s timeout, because last deploy it hung six
  hours politely waiting for the world to say hello back."

Candidate B (feature flags / gradual rollout):
  "Only 3 lines print it; the other 397 are 61 feature flags, a 0.01%
  rollout, and a kill switch, because last time we greeted 100% of the
  world at once, Support got 14,000 tickets asking who we were."

Candidate C (localisation / compliance):
  "It's 2 lines for Hello World and 398 so 'Hello' survives 47 locales,
  RTL mirroring, a plural-forms table for a word with no plural, and
  Legal's ban on greeting jurisdictions that never opted in."

Why B and C were rejected: B's feature-flag-plus-kill-switch framing is
the angle every entrant reaches for first, so it reads familiar before
the twist lands. C has one good gag (plural forms for a word with no
plural) but needs four clauses to set it up, and the compliance tail
drifts back toward the legal/prod-safety framing that already lost.
A wins: concrete config keys a dev would really write (retry_backoff,
circuit breaker, 30s timeout), a believable incident-report voice, and
the surprise saved for the final clause -- the program wasn't broken,
it was being polite. One line, one sentence, tight.
"""

import os
import sys
from pathlib import Path

EXCUSE = (
    "Line 399 prints 'Hello, World'; lines 1\u2013398 are retry_backoff, "
    "a circuit breaker, and a 30s timeout, because last deploy it hung "
    "six hours politely waiting for the world to say hello back."
)


def self_check(line: str) -> None:
    """Gates the entry must pass before anything is written out."""
    assert line == line.strip(), "no leading/trailing whitespace"
    assert "\n" not in line and "\r" not in line, "exactly one line"
    assert line.count(".") == 1 and line.endswith("."), "one sentence"
    assert 80 <= len(line) <= 280, f"tight one-liner, got {len(line)} chars"
    assert "Hello, World" in line, "names the greeting it excuses"
    assert "399" in line and "398" in line, "accounts for all 400 lines"
    line.encode("utf-8")  # must be clean UTF-8


def main() -> int:
    self_check(EXCUSE)
    payload = (EXCUSE + "\n").encode("utf-8")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    target = Path(out_dir) / "entry.txt" if out_dir else Path("entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(payload)

    readback = target.read_bytes()
    if readback != payload:
        print(f"readback mismatch: wrote {len(payload)} bytes, "
              f"read {len(readback)}", file=sys.stderr)
        return 1

    print(EXCUSE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
