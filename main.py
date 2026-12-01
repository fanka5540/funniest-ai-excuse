"""Entry for the make.fun contest "The Funniest Excuse an AI Ever Gave".

Writes the entry line to /output/entry.txt.
"""

import os

LINE = "I didn't hallucinate, I was just confidently beta-testing reality."
OUTPUT_PATH = "/output/entry.txt"


def write_entry(path, text):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main():
    write_entry(OUTPUT_PATH, LINE)


if __name__ == "__main__":
    main()
