#!/usr/bin/env python3
"""Entry for make.fun bounty 'Sorry, I Heard That Wrong'.

Writes a single-line apology from a smart speaker that misheard its
owner to the harness output path. The repo is mounted read-only by the
grader, so no local file write is ever attempted unguarded.
"""

import os

LINE = (
    "Sorry, I heard 'order paper towels' as 'order a pet owl.' "
    "Gerald arrives Thursday and he already judges you."
)


def main() -> None:
    # The harness sets OUTPUT_PATH; default matches the kit's
    # /output/entry.txt contract. Exactly one line, 108 characters,
    # well inside the 140-character gate.
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Best-effort local copy for humans running this outside the
    # sandbox; the grader mounts the repo read-only, so a failure
    # here must never abort the run.
    try:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
