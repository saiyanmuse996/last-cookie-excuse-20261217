"""Last cookie excuse: one chip left, a warm home, a short future."""
from pathlib import Path

LINE = (
    "It had one chocolate chip left and looked lonely, so I gave it "
    "a warm home and a very short future."
)
assert 1 <= len(LINE) <= 120, len(LINE)
assert "\n" not in LINE and LINE.strip() == LINE


def deliver() -> Path:
    folder = Path("/output")
    try:
        folder.mkdir(parents=True, exist_ok=True)
    except OSError:
        folder = Path("output")
        folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    print(deliver(), len(LINE), LINE)
