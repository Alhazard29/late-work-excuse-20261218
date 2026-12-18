#!/usr/bin/env python3
"""LateLine - App Store listing entry.

Writes one App Store description to /output/entry.txt.
The judge brief for this competition rewards a real store listing:
benefit in the first sentence, concrete features, scannable flow,
and a fresh closing line that invites the download.
"""

import os
from pathlib import Path

# The listing itself. Sentence one carries the core benefit and the
# odd precise detail (8:47); the feature list keeps it scannable on
# a phone; the closing line flips lateness into a plan.
LISTING_LINES = [
    "LateLine — the excuse, handled.",
    "Turn a panicked 8:47 a.m. into a believable, boss-ready excuse "
    "for being late to work in ten seconds.",
    "- Pick who you face: strict manager, kind lead, or HR",
    "- Set the honesty slider, from sheepish to shameless",
    "- Get three one-liners matched to your commute, weather and calendar",
    "- Save favorites, schedule the send, and never repeat an excuse "
    "within 30 days",
    "Download LateLine tonight; tomorrow, be late like you planned it.",
]

LISTING = "\n".join(LISTING_LINES) + "\n"


def output_path() -> Path:
    """Return where entry.txt belongs (grader default: /output)."""
    base = os.environ.get("OUTPUT_DIR", "/output")
    return Path(base) / "entry.txt"


def main() -> None:
    os.umask(0o022)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    # Write bytes explicitly so both grader runs are byte-identical
    # regardless of locale or newline translation.
    target.write_bytes(LISTING.encode("utf-8"))
    # Output files must be readable by the grader's other user.
    target.chmod(0o644)


if __name__ == "__main__":
    main()
