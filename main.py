"""One funny, realistic prediction for 2030: family tech, warmly."""

from pathlib import Path

LINE = "By 2030, Grandma's video calls will start with the ceiling, end with soup advice, and somehow fix problems no app could."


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
