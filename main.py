"""One funny, realistic prediction for 2030."""

from pathlib import Path

LINE = "By 2030, Grandma's robot vacuum will have a name, a birthday cake, and a stricter bedtime than the grandkids."


def main() -> None:
    if not 1 <= len(LINE) <= 160:
        raise ValueError(len(LINE))
    out = Path("/output")
    try:
        out.mkdir(parents=True, exist_ok=True)
    except OSError:
        out = Path("output")
        out.mkdir(exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(len(LINE), LINE)


if __name__ == "__main__":
    main()
