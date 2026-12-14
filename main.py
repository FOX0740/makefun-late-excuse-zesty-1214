"""Write a one-line late excuse to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "Sorry I'm late; my smart fridge locked me in a staring contest "
    "over the last yogurt and only released me when I apologized to the leftovers."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 160, len(text)
    assert text.endswith(".")
    # One sentence only: the sole full stop is the final character.
    assert text.count(".") == 1 and ";" in text
    try:
        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(text + "\n", encoding="utf-8")
        assert output.read_text(encoding="utf-8").strip() == text
    except OSError:
        fallback = Path("entry.txt")
        fallback.write_text(text + "\n", encoding="utf-8")
        assert fallback.read_text(encoding="utf-8").strip() == text


if __name__ == "__main__":
    main()
