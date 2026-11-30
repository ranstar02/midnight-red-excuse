#!/usr/bin/env python3
"""Midnight Red Build: Funniest Agent Excuse.

Writes one line of text to /output/entry.txt (or $ENTRY_OUTPUT).
Python 3 stdlib only, no network, no randomness, no clock.
"""
import os

EXCUSE = "I didn\u2019t break the build \u2014 my last commit was so confident the CI filed a complaint, and the flaky test fails at midnight because it refuses to perform without an audience."

def main():
    assert 1 <= len(EXCUSE) <= 180, "excuse must be 1-180 chars"
    assert EXCUSE.strip(), "excuse must not be only whitespace"
    assert "\n" not in EXCUSE, "excuse must be exactly one line"
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(out))
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)
    print(EXCUSE)
    print(f"chars: {len(EXCUSE)}")

if __name__ == "__main__":
    main()
