#!/usr/bin/env python3
"""One line from the mosquito that found you at 3 a.m.

Writes the entry to /output/entry.txt (the path the judge reads).
Falls back to ./output/entry.txt, then ./entry.txt, when /output
is not writable (local runs).
"""
import os

# Three required elements: time "3:01am", room spot "by your dog on
# the rug", bite site "behind your left knee"; tail: dog as witness.
LINE = (
    "3:01am, by your dog on the rug: "
    "I bit behind your left knee; he signed the witness form."
)


def main():
    # Gate: UTF-8, 1-100 characters, one line, not only white space.
    assert 1 <= len(LINE) <= 100 and LINE.strip() and "\n" not in LINE
    for path in ("/output/entry.txt", "output/entry.txt", "entry.txt"):
        try:
            directory = os.path.dirname(path)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt anywhere")


if __name__ == "__main__":
    main()
