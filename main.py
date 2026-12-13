"""Write one wallet's Yelp review of its owner to /output/entry.txt.

The review: the wallet keeps renewing the owner's late dad's
streaming profile because the owner cannot press cancel, and every
month Dad still asks who's watching. Two stars, fondly.
"""

import os

LINE = (
    "★★☆☆☆ I keep renewing his late dad's $15.99 streaming profile "
    "because he can't press cancel; every month Dad asks who's watching."
)


def validate(line: str) -> str:
    """Hold the line to the gate and the brief.

    Gate: UTF-8 text of 1-199 characters, not only white space.
    Brief: one English line, a wallet's Yelp-style review of its
    owner's spending, star-rating energy, at least one specific
    impulse buy or forgotten subscription.
    """
    assert 1 <= len(line) <= 199, "entry must be 1-199 characters"
    assert "\n" not in line, "entry must be exactly one line"
    assert line.strip(), "entry must not be only white space"
    assert line == line.strip(), "entry must not pad the line with spaces"
    rating = line.split(" ", 1)[0]
    assert len(rating) == 5, "rating must show five star slots"
    assert set(rating) <= {"★", "☆"}, "rating must be stars only"
    assert 1 <= rating.count("★") <= 5, "rating must be one to five stars"
    assert "$" in line, "review must name a concrete amount"
    assert "streaming profile" in line, "review must name the subscription"
    assert "can't press cancel" in line, "the fondness must survive the sting"
    # Two stars exactly: one for a son who cannot press cancel, one
    # for a dad who still asks who's watching. The $15.99 a month
    # cost him the other three.
    assert rating.count("★") == 2, "the wallet settled on two stars"
    return line


def describe(line: str) -> str:
    """Summarise a checked line for a human reading the terminal.

    The summary never reaches the output file; it exists so a person
    running this by hand can see the shape of the verdict at a glance
    without opening anything.
    """
    filled = line.count("★")
    empty = line.count("☆")
    words = len(line.split())
    return f"{words} words, {filled} filled stars, {empty} empty slots"


def main() -> None:
    validate(LINE)
    # A quiet sanity echo: shape only, never the line itself, so logs
    # stay clean while a broken edit still shows up immediately.
    assert describe(LINE).startswith("21 words")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
