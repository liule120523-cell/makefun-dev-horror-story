import os
from pathlib import Path

LINE = (
    "The restore worked perfectly, and that was the horror: for eleven months "
    "our flawless backups had copied an empty database, and production had just been dropped."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, "entry must be one sentence of at most 200 characters"
    assert LINE.count(".") == 1 and LINE.endswith("."), "entry must be one sentence"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
