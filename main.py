"""Write the cron job confession entry."""
import os
from pathlib import Path

ENTRY = (
    "Confession: I run every minute because once a month felt like "
    "commitment, and I panic-schedule like it's a personality."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
