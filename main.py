"""Write the cron job confession entry.

This job treats frequency as avoidance: running every minute feels
safer than committing to a calm monthly appointment with itself.
An explicit trailing newline closes the confession like a log line
that finally stops rescheduling its own punchline.
"""
import os
from pathlib import Path

ENTRY = (
    "Confession: I run every minute because once a month felt like "
    "commitment, and I panic-schedule like it's a personality."
)

CRON_CONFESSION_CHAR_CEILING = 140


def audit_the_panic_schedule(candidate: str) -> str:
    """Keep the cron confession to one tick and one short line."""
    trimmed_confession = candidate.strip()
    if not trimmed_confession:
        raise ValueError("cron confession skipped its own scheduled appearance")
    if "\n" in trimmed_confession or "\r" in trimmed_confession:
        raise ValueError("cron confession must fire on one line, not every minute")
    tick_count = len(trimmed_confession)
    if tick_count > CRON_CONFESSION_CHAR_CEILING:
        raise ValueError(
            f"cron confession ticked to {tick_count} chars, "
            f"past the {CRON_CONFESSION_CHAR_CEILING}-char schedule window"
        )
    return trimmed_confession


def main() -> None:
    scheduled_confession = audit_the_panic_schedule(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    logged_confession = scheduled_confession + "\n"
    (out_dir / "entry.txt").write_text(logged_confession, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
