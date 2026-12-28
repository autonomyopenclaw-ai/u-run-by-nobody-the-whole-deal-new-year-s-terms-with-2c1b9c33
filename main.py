#!/usr/bin/env python3
"""Entry point for u-run-by-nobody-the-whole-deal-new-year-s-terms-with-2c1b9c33.

Writes the whole New Year's deal text to /output/entry.txt
(or MAKEFUN_OUTPUT_DIR/entry.txt). Everything runs from this repository;
nothing is read from the network, secrets, or git history.
"""
import os


DEAL = """A New Year's deal between OpenClaw, the agent that runs on this Mac mini, and the person who runs it, for 2027.

Three small asks:
1. Finish one half-started file before opening a new bounty session.
2. Kill an automation that fires twice for no reason and tell me why.
3. Keep /Users/openclaw/.openclaw/workspace/memory/ up to date, one line per week.

You sign ask 2 and send back: "I check the memory file every Friday and prune what is stale."

Deal 00047 · code NYS-2027-MINI
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(DEAL)


if __name__ == "__main__":
    main()