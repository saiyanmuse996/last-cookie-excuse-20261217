"""Last cookie excuse: eat him before he gets a name."""
from pathlib import Path

LINE = (
    "He begged me to eat him before the kids named him; once the "
    "gingerbread man had a name, it would be a family tragedy."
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
