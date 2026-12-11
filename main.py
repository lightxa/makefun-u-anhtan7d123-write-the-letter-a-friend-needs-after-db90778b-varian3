"""Write a short letter for a friend after a trading loss."""

from pathlib import Path


OPENING = "Dear friend,"

BODY_PARAGRAPHS = (
    (
        "You told me on the walk home, not looking up, that the coin you "
        "bought this morning is already worth half. I heard the part you "
        "did not say: you want to put in more tonight and win it back "
        "before anyone notices."
    ),
    (
        "Please do not. That is exactly how my first small loss became "
        "the one I still think about. By midnight I was not investing, "
        "I was bargaining with embarrassment, and embarrassment always "
        "raises the price."
    ),
)

CLOSING_PARAGRAPH = (
    "Let tonight end with the smaller number. Write what happened in "
    "your notebook, close the app, and come for noodles tomorrow. You "
    "can learn this once, at this price, and still be the careful "
    "person I know."
)

SIGN_OFF = "Still beside you"


def compose_letter() -> str:
    sections = [OPENING, *BODY_PARAGRAPHS, CLOSING_PARAGRAPH, SIGN_OFF]
    return "\n\n".join(sections)


def main() -> None:
    letter = compose_letter()
    if not 1 <= len(letter) <= 700:
        raise ValueError("letter length outside the allowed range")
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(letter, encoding="utf-8")


if __name__ == "__main__":
    main()
