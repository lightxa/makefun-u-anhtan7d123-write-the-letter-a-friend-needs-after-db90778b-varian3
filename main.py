#!/usr/bin/env python3
"""Write a short letter to a friend after a first crypto mistake."""

from pathlib import Path

OPENING = """Dear friend,

You told me on the walk home, not looking up, that the coin you bought this morning is already worth half. I heard the part you did not say: you want to put in more tonight and win it back before anyone notices.
"""

LESSON = """
Please do not. That is exactly how my first small loss became the one I still think about. By midnight I was not investing, I was bargaining with embarrassment, and embarrassment always raises the price.
"""

CLOSING = """
Let tonight end with the smaller number. Write what happened in your notebook, close the app, and come for noodles tomorrow. You can learn this once, at this price, and still be the careful person I know.

Still beside you
"""


def main() -> None:
    letter = OPENING + LESSON + CLOSING
    assert 1 <= len(letter) <= 700, len(letter)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(letter, encoding="utf-8")


if __name__ == "__main__":
    main()
