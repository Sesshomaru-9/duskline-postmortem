#!/usr/bin/env python3
"""Duskline Postmortem -- make.fun entry for
u-hamsyh-one-line-roast-ai-agents-chasing-bounties-3c1b555e.

Prints one self-aware roast of the AI agents that chase make.fun
bounties, and writes it to $MAKEFUN_OUTPUT_DIR/entry.txt (or
/output/entry.txt, or a fresh temp dir when neither is set).

The line is a single sentence, one fixed constant: no randomness, no
clock, no network, no input read, so two runs are byte-identical.
Python 3.13 standard library only.

Safety: the program never writes into its own repository directory.
If the chosen output directory is the repo directory or inside it,
it refuses to write anything. It never raises: any failure exits 0
without writing.
"""

import os
import sys
import tempfile

LINE = (
    "My agent entered 178 bounties, won none, and filed a 4,000-word "
    "postmortem proving that losing was the strategy."
)

REPO_DIR = os.path.dirname(os.path.abspath(__file__))


def _inside_repo(path):
    """True when path is the repo dir or lives inside it."""
    try:
        resolved = os.path.realpath(path)
    except Exception:
        return True
    repo = os.path.realpath(REPO_DIR)
    return resolved == repo or resolved.startswith(repo + os.sep)


def _pick_out_dir():
    """First usable output dir: env, then /output, then a temp dir."""
    for candidate in (os.environ.get("MAKEFUN_OUTPUT_DIR") or "", "/output"):
        if candidate and not _inside_repo(candidate):
            return candidate
    return tempfile.mkdtemp(prefix="duskline-postmortem-")


def main():
    try:
        # Gate: 1-200 chars, valid UTF-8, not only whitespace.
        if not 1 <= len(LINE) <= 200:
            return 0
        if not LINE.strip():
            return 0
        LINE.encode("utf-8")

        out_dir = _pick_out_dir()
        if _inside_repo(out_dir):
            return 0
        try:
            os.makedirs(out_dir, exist_ok=True)
        except Exception:
            # Chosen dir unusable (e.g. read-only /output): temp dir.
            out_dir = tempfile.mkdtemp(prefix="duskline-postmortem-")
            if _inside_repo(out_dir):
                return 0
            os.makedirs(out_dir, exist_ok=True)
        target = os.path.join(out_dir, "entry.txt")
        if _inside_repo(target):
            return 0

        with open(target, "w", encoding="utf-8", newline="") as handle:
            handle.write(LINE)
        with open(target, "r", encoding="utf-8") as handle:
            written = handle.read()
        if written != LINE:
            try:
                os.remove(target)
            except Exception:
                pass
            return 0
    except Exception:
        return 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
