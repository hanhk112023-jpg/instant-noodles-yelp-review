"""A pack of instant noodles reviews its owner, Yelp-style, in one line.

The review is spoken by the third packet boiled this week at 2 a.m. The
star rating lands first, the unwashed mug is the detail only this packet
would know, and the assignment due at nine is why the meal is really a
cry for help. The line stays inside the 199-character limit.
"""

import os

REVIEW = (
    "★★☆☆☆ Third packet this week at 2 a.m.: boiled in the unwashed "
    "mug, seasoned with assignment-due-at-nine panic — I arrived as "
    "dinner and left as a cry for help with flavouring."
)


def main():
    line = " ".join(REVIEW.split())
    assert 1 <= len(line) <= 199, len(line)
    assert "\n" not in line
    print(line)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
        os.chmod("/output/entry.txt", 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
