"""Cake for emergencies: one entry, written verbatim for the blind judge."""

import os

ENTRY = "By 2030, Grandma's fridge will order her groceries, judge my midnight snacks, and still hide one slice of cake for emergencies."

assert 1 <= len(ENTRY) <= 160, len(ENTRY)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    print(path, len(ENTRY))


if __name__ == "__main__":
    main()
