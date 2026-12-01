"""Write one defense of a weird food combo to /output/entry.txt.

The entry defends fries dipped in a chocolate milkshake by
contrast: hot, salty, crisp fries against a cold, sweet shake.
This program writes that single line, unchanged, to the file.
The line stays within the competition's 199-character limit.
"""

import os

ENTRY = "Fries dipped in a chocolate milkshake are perfect: hot, salty and crisp meets cold, sweet and creamy, so every bite is a tiny temperature tantrum your tongue thanks you for."

assert 1 <= len(ENTRY) <= 199, "entry must be 1-199 characters"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
