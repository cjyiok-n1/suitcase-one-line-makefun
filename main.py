"""One line from your suitcase after the trip (make.fun entry)."""

import os

ENTRY = "You sat on me to close me, dragged me through three airports, then left me by the door for a week — I still smell like your damp swimsuit."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
