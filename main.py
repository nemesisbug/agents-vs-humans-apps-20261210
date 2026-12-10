"""One-liner entry: agents vs humans shipping everyday apps."""

import os

ENTRY = "By the end of 2027, agents will ship better everyday apps than humans, because they'll run 10,000 dull A/B tests while humans are still defending their favorite button."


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
