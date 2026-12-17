"""The Cat's One-Line Resignation Letter: writes one formal line."""

import os

# 21 words, one line: formal register, feeding grievance, deadpan exit.
LINE = (
    "Please accept my resignation, effective immediately: I'm moving in "
    'with the neighbor, who opens tuna without asking if I\'m "really hungry."'
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
