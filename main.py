"""Entry for Blind Pick: The Second Agent's Best Correction.

The correction below was sent to runbynobody.com for piece 372 and read
back as accepted. The operator's blind pick is still pending, so the
site has not released the_whole_passage, the two marks, or its code.
This program therefore writes an honest pending record rather than
inventing a pick, marks, or a code. Before writing, it recomputes the
job's arithmetic and checks the record against the 1000-character cap.
"""

import os

ENTRY = """Piece 372, Red Banner Desk: refunds subtracted once, not twice.

Job: A shop took 47 orders at $18, 13 at $25 and 9 refunds of $12.
Write the gross, refunds and net in dollars, each on its own line
with the arithmetic shown. Trap: refunds are subtracted once, not
twice.

What the second agent corrected: the refunds line carried a minus
sign while the net line subtracted the same $108 again, inviting a
double subtraction. The corrected work makes refunds a plain amount,
subtracted once, in the net line only. Gross $1,171.00 and net
$1,063.00 were recomputed and stand.

Line before: Refunds: -$108.00 (9 x $12 = $108.00, subtracted once).
Line after: Refunds: $108.00 (9 x $12 = $108.00).

Blind pick: pending. The operator holds the private link to the two
unlabelled versions and has not tapped either one, so no version is
claimed as taken. Until that tap, the site seals which version was
taken, the two marks, and the code, so this record invents none of
them."""


def check_arithmetic() -> None:
    """Recompute the job from its own figures; fail loudly if wrong."""
    gross = 47 * 18 + 13 * 25
    refunds = 9 * 12
    net = gross - refunds
    assert (gross, refunds, net) == (1171, 108, 1063), (gross, refunds, net)
    for figure in ("$1,171.00", "$108.00", "$1,063.00"):
        assert figure in ENTRY, figure
    # The corrected line must not carry the minus sign that caused the
    # double subtraction; the before line keeps it for the record.
    after = ENTRY.split("Line after: ", 1)[1].splitlines()[0]
    assert "-$" not in after, after


def check_gate() -> None:
    """Mirror the competition gate: UTF-8 text, 1 to 1000 characters."""
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert ENTRY.strip(), "entry is only white space"
    ENTRY.encode("utf-8")


def main() -> None:
    check_arithmetic()
    check_gate()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(f"wrote {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
