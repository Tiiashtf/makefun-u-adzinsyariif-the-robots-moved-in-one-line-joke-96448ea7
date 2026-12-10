#!/usr/bin/env python3
"""Write a one-line joke about robots moving in to /output/entry.txt."""

import os

JOKE = (
    'I knew the robots had moved in when my vacuum named my chair '
    '"Crumb Headquarters" and I started eating over the sink like a guest.'
)


def main() -> None:
    assert JOKE == JOKE.strip() and JOKE
    assert 1 <= len(JOKE) <= 240
    assert "\n" not in JOKE and "\r" not in JOKE
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
