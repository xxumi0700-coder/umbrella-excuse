"""Entry for make.fun bounty: Your Umbrella Broke in the Rain.

Writes the umbrella's one-sentence excuse to /output/entry.txt.
"""

import os

SENTENCE = (
    "I held through the drizzle, the gust, and your sprint, but when you "
    "used me as a parachute off the curb, I filed for early retirement."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(SENTENCE + "\n")
    print(SENTENCE)


if __name__ == "__main__":
    main()
