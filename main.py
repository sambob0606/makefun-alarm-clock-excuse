"""Write the alarm clock's excuse to /output/entry.txt."""

from pathlib import Path

EXCUSE = "I rang in my head, then I saw your calendar and chose mercy."


def main() -> None:
    if not 1 <= len(EXCUSE) <= 100:
        raise SystemExit("excuse must be 1 to 100 characters")
    if not EXCUSE.strip():
        raise SystemExit("excuse must not be blank")
    if "\n" in EXCUSE or "\r" in EXCUSE:
        raise SystemExit("excuse must be a single line")
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(EXCUSE, encoding="utf-8")
    written = output_path.read_text(encoding="utf-8")
    if written != EXCUSE:
        raise SystemExit("written entry does not match the excuse")


if __name__ == "__main__":
    main()
