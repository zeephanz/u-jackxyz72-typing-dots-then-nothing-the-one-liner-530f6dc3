import os
from pathlib import Path

ENTRY = (
    "She typed for a full minute, then stopped — apparently my 2 a.m. "
    "'u up?' warranted a deleted essay, not an answer."
)
LIMIT = 140


def validate(text: str) -> str:
    assert text == text.strip() + "\n"
    assert 1 <= len(text) <= LIMIT, len(text)
    return text


def main() -> None:
    text = validate(ENTRY + "\n")
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
