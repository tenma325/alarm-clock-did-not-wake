"""The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You.

This program lets the alarm clock plead its own case. It did ring,
it insists, right on time at six. What happened next was not a
malfunction but a negotiation: a hand came out of the blankets,
swatted it into next Tuesday, and the clock chose to respect the
clearly communicated boundary.

The excuse gives the clock a professional's pride. Having been
rejected so decisively, it rolled over and snoozed on its owner's
behalf, doing the sleeping properly and with commitment, the way
it does everything. The human slept in. The clock merely unionised
the snooze and took the shift itself.

Running the script writes that single line to /output/entry.txt,
keeping it to one line and within the 160 character limit.
"""

from pathlib import Path

ENTRY_TEXT = (
    "I rang at six, you swatted me into next Tuesday, so I took the "
    "hint, rolled over, and snoozed professionally on your behalf."
)

OUTPUT_PATH = Path("/output/entry.txt")
CHARACTER_LIMIT = 160


def count_swats_received() -> int:
    """Return how many times the clock was swatted that morning."""
    return 1


def build_excuse(swat_count: int) -> str:
    """Assemble the clock's excuse, citing the decisive swat."""
    line = (
        "I rang at six, you swatted me into next Tuesday, so I took the "
        "hint, rolled over, and snoozed professionally on your behalf."
    )
    assert swat_count == 1, "one swat was message enough"
    return line


def snooze_report(line: str) -> str:
    """Summarise the professional snooze the clock performed."""
    return (
        f"excuse delivered in {len(line)} characters; snooze listed as "
        "professional, unbroken, and performed entirely for the owner"
    )


def clock_policy() -> str:
    """Record the clock's official policy on being swatted."""
    return "one swat counts as a signed request for more sleep"


def bedside_report_note() -> str:
    """Record the bedside table's view of the whole incident."""
    return "the table felt one ring, one swat, then eight hours of peace"


def check_line(line: str) -> None:
    """Guard the bounty rules: one line only, within the limit."""
    assert "\n" not in line, "the excuse must stay on a single line"
    assert len(line) <= CHARACTER_LIMIT, f"too long: {len(line)} characters"
    assert clock_policy().startswith("one swat")


def main() -> None:
    excuse = build_excuse(count_swats_received())
    assert excuse == ENTRY_TEXT
    check_line(excuse)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(excuse + "\n", encoding="utf-8")
    print(f"wrote {len(excuse)} characters to {OUTPUT_PATH}")
    print(snooze_report(excuse))


if __name__ == "__main__":
    main()
