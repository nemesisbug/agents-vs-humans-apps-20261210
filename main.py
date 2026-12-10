"""One-liner entry: agents vs humans shipping everyday apps."""

import os

ENTRY = "By the end of 2027, humans will still ship better everyday apps, because agents optimize the metric you gave them while humans notice the metric was wrong."


def _write(directory):
    os.makedirs(directory, exist_ok=True)
    with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


def main():
    try:
        _write("/output")
    except OSError:
        _write("output")
    print(ENTRY)


if __name__ == "__main__":
    main()
