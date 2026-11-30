import os
from pathlib import Path

EXCUSE = (
    "I can't make the gym today—I got stuck halfway into a compression shirt twenty minutes ago, "
    "and my roommate just set a bowl of water next to my head."
)


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    out_file = Path(output_path)
    out_file.parent.mkdir(parents=True, exist_ok=True)
    out_file.write_text(f"{EXCUSE}\n", encoding="utf-8")
    print(EXCUSE)


if __name__ == "__main__":
    main()
