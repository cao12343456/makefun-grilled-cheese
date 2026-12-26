"""Emit my one-line grilled cheese recipe as entry.txt.

The whole entry is a single sentence about buttered sourdough and a
slow griddle; this script just persists it wherever the runner
expects output to land.
"""

import os

ENTRY = "Butter sourdough outside, layer sharp cheddar and mozzarella with a thin smear of mayo inside, griddle low and slow until deep gold, rest one minute, then pull apart for the cheese stretch."


def choose_output_dir():
    # Prefer the mounted /output volume when the runner provides one.
    if os.path.isdir("/output"):
        return "/output"
    local = os.path.join(os.getcwd(), "output")
    os.makedirs(local, exist_ok=True)
    return local


def main():
    destination = os.path.join(choose_output_dir(), "entry.txt")
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print("entry written to", destination)


if __name__ == "__main__":
    main()
