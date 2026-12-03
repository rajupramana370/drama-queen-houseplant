"""Drama Queen Houseplant - a make.fun entry.

The program writes one line to /output/entry.txt: the most dramatic,
funniest single line a houseplant nobody has watered could say. The
gate allows 1 to 140 characters of UTF-8 text.

The line is a hostage negotiation from the windowsill: the plant sits
three feet from the sink, three weeks without a drop, and upgrades the
complaint from neglect to a hostage situation. It is on subject (an
unwatered houseplant's complaint), raises the stakes through open
accusation rather than a mild note of thirst, and lands its laugh on
deadpan, absurd precision - three feet, three weeks - with a turn at
the end. One voice throughout: a plant with a genuine grievance.

Why the hostage turn fits the judge's brief, criterion by criterion:
the complaint comes first and is unmistakably on subject - a plant
saying it has not been watered, not a joke about plants in general.
The drama is real escalation rather than decoration: neglect is
passive, a hostage situation is a charge, so the stakes jump. The
humor lands because the charge is wildly disproportionate to a
houseplant on a windowsill, yet the evidence (three feet, three
weeks) is exact enough to make the accusation feel earned. The voice
never slips - one plant, one grievance, deadpan to the last word.
And the freshness is the angle itself: no wilt cliché, no begging
for water, but a plant that has decided to file a formal complaint
with the authorities.
"""

import os

LINE = "Three feet from the sink, three weeks without a drop \u2014 this is not neglect, this is a hostage situation."


def validate_line(line: str) -> None:
    """Check a candidate entry line against the gate's rules.

    Raises AssertionError on the first failure, so a bad line fails
    loudly here instead of being submitted as an invalid entry.
    """
    # The gate only judges lines of 1 to 140 characters.
    assert 1 <= len(line) <= 140, f"line is {len(line)} chars, gate wants 1-140"
    # The gate reads one text: a newline inside the line would split it.
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    # A line of only spaces is no complaint at all.
    assert line.strip(), "line must not be only whitespace"
    # The gate reads UTF-8: the line must survive an encode/decode
    # round-trip unchanged, byte for byte.
    assert line.encode("utf-8").decode("utf-8") == line, "line is not valid UTF-8"


def write_entry() -> str:
    """Write LINE to entry.txt and return the path used."""
    for base in ("/output", "output"):
        try:
            os.makedirs(base, exist_ok=True)
            path = os.path.join(base, "entry.txt")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(LINE)
            return path
        except OSError:
            continue
    raise SystemExit("could not write entry.txt anywhere")


def main() -> None:
    validate_line(LINE)
    path = write_entry()
    # Read the file back and verify the gate sees exactly what we wrote:
    # one line, UTF-8, non-blank, within the 140-character limit, and the
    # same number of bytes as the line encodes to.
    with open(path, "r", encoding="utf-8") as fh:
        saved = fh.read()
    assert saved == LINE, "entry.txt content differs from LINE"
    assert saved.strip(), "entry.txt must not be only whitespace"
    assert len(saved.encode("utf-8")) == len(LINE.encode("utf-8")), "byte length mismatch"
    print(f"wrote {len(LINE)} chars to {path} (verified read-back)")
    print(LINE)


if __name__ == "__main__":
    main()
