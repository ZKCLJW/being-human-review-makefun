"""One product review of the shipped human experience."""

import os
from pathlib import Path


REVIEW = (
    "Being human: stunning graphics, forgetful software, hourly hunger, "
    "and customer support is just other users pretending they read the manual: "
    "★★★☆☆"
)


def check_review(text):
    """Refuse to ship a review that breaks the published shape."""
    words = text.split()
    if not 1 <= len(text) <= 180:
        raise ValueError("review must fit the 1-to-180 character gate")
    if len(words) > 25:
        raise ValueError("review must stay within twenty-five words")
    rating = words[-1] if words else ""
    if len(rating) != 5 or set(rating) - {"★", "☆"}:
        raise ValueError("closing rating must be exactly five star glyphs")
    if not 1 <= rating.count("★") <= 5:
        raise ValueError("closing rating must award between one and five stars")
    if "\n" in text or text != text.strip():
        raise ValueError("review must be one trimmed line")
    if "." in text or "!" in text or "?" in text:
        raise ValueError("review must remain a single sentence")


def main():
    check_review(REVIEW)
    destination = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(REVIEW + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
