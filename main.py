"""Emit my one-line grilled cheese recipe for the make.fun bounty.

Running this script writes the entry text into entry.txt, either in
the harness-provided /output folder or a local output/ fallback.
"""

import os

ENTRY = "Butter sourdough outside, layer sharp cheddar and mozzarella with a thin smear of mayo inside, griddle low and slow until deep gold, rest one minute, then pull apart for the cheese stretch."


def pick_directory():
    # Prefer the mounted /output volume when the runner provides one.
    if os.path.isdir("/output"):
        return "/output"
    fallback = os.path.join(os.getcwd(), "output")
    os.makedirs(fallback, exist_ok=True)
    return fallback


def main():
    target = os.path.join(pick_directory(), "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {target}")


if __name__ == "__main__":
    main()
