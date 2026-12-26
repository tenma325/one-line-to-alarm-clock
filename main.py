"""One Line You Say to Your Alarm Clock, muttered half asleep.

This program captures the exact negotiation that happens in the
dark, at the first ring, when the bed is warm and the day has not
yet earned anyone's cooperation. The speaker is not awake enough
to lie well, which is precisely why the line works: it bargains.

Five more minutes are requested, a complete personality change is
promised for tomorrow, and the blanket is treated as a legal
representative. The clock has heard all of it before, of course,
and it will hear the same treaty again tomorrow morning.

Running the script writes that single line to /output/entry.txt,
keeping it to one line of at most 160 characters.
"""

from pathlib import Path

ENTRY_TEXT = (
    "Five more minutes and I swear I'll become a morning person tomorrow "
    "\u2014 today I'm just negotiating from under the blanket."
)

OUTPUT_PATH = Path("/output/entry.txt")
CHAR_LIMIT = 160


def blanket_defence() -> str:
    """Return the blanket's position in the morning negotiation."""
    return "the blanket objects to any verdict reached before coffee"


def tomorrow_pledge() -> str:
    """Describe the personality change promised, starting tomorrow."""
    return "a morning person, allegedly, from tomorrow onwards"


def build_line() -> str:
    """Assemble the line exactly as it is muttered at the first ring."""
    line = (
        "Five more minutes and I swear I'll become a morning person tomorrow "
        "\u2014 today I'm just negotiating from under the blanket."
    )
    assert blanket_defence().startswith("the blanket objects")
    return line


def snooze_history() -> str:
    """Record how many times this same treaty has been signed before."""
    return "this exact bargain has been struck every weekday since March"


def ringtone_diplomacy() -> str:
    """Note the clock's side of the negotiation, for the record."""
    return "the clock rings again in five minutes, unconvinced but punctual"


def check_line(line: str) -> None:
    """Guard the format: one line only, within the alarm limit."""
    assert "\n" not in line, "the line must stay on a single line"
    assert 1 <= len(line) <= CHAR_LIMIT, f"bad length: {len(line)}"


def main() -> None:
    line = build_line()
    assert line == ENTRY_TEXT
    check_line(line)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")
    print(f"wrote {len(line)} characters to {OUTPUT_PATH}")
    print(tomorrow_pledge())


if __name__ == "__main__":
    main()
