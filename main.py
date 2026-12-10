#!/usr/bin/env python3
"""Write a one-line joke about robots moving in to /output/entry.txt."""

import os

JOKE = (
    'I knew the robots had moved in when my vacuum named my chair '
    '"Crumb Headquarters" and I started eating over the sink like a guest.'
)


def validate(text: str) -> str:
    """Return text unchanged if it fits the one-line gate, else raise."""
    if text != text.strip() or not text:
        raise ValueError("joke must be non-empty with no surrounding space")
    if not 1 <= len(text) <= 240:
        raise ValueError("joke must be 1 to 240 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("joke must be a single line")
    return text


def main() -> None:
    joke = validate(JOKE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(joke + "\n")


if __name__ == "__main__":
    main()
