"""The 2 AM Fridge Excuse — make.fun entry.

Writes one line (at most 15 words, at most 100 characters) to
/output/entry.txt: the excuse a smart fridge gives at 2 AM when
all the snacks are gone.
"""

import os

# Sixteen candidates were drafted (crime-scene light, yogurt witness,
# snack emancipation, expired good intentions, and more). Round one
# cut them to the guilt-driven lines; round two traded the vivid but
# passive crime-scene image for an active confession: the fridge
# itself handed over the last pudding, to a version of you it trusted.
# "Sorry" gives it remorse, "midnight-you" is the fresh turn, and
# "he swore you'd understand" lands the betrayal in five words.
LINE = "Sorry, I gave the last pudding to midnight-you. He swore you'd understand."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
