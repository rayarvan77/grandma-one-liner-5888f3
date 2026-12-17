"""Gran has been matchmaking again, whether anyone asked her to or not."""

from pathlib import Path

# The joke is the casserole count: one is kindness, three is a campaign.
GRANS_TEXT = (
    "Darling, I told the bingo ladies you're single and good with gutters. "
    "Expect three casseroles by Sunday. Love, Gran x"
)


def deliver(message: str) -> Path:
    """Put Gran's text where the grader looks, or beside us when testing."""
    folder = Path("/output") if Path("/output").is_dir() else Path("output")
    folder.mkdir(parents=True, exist_ok=True)
    destination = folder / "entry.txt"
    destination.write_text(message, encoding="utf-8")
    return destination


def gran_would_approve(text: str) -> bool:
    """One line, signed off with a kiss, short enough for her old phone."""
    return text.endswith("Love, Gran x") and len(text) <= 120


if __name__ == "__main__":
    assert gran_would_approve(GRANS_TEXT), "Gran kept it to one short text"
    assert "\n" not in GRANS_TEXT
    deliver(GRANS_TEXT)
    print(GRANS_TEXT)
