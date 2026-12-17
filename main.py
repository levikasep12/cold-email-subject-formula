"""The Cold-Email Subject Line Formula.

A reusable fill-in formula plus one filled example, under 40 words
total. The formula forces the three things that earn an open from a
busy stranger: their name, a specific observed trigger at their
company (proof this is not a blast), and a measurable outcome with
a timeframe (a reason to open now, not someday). Every bracket is
a slot a cold-outreach team refills per recipient; nothing in the
formula depends on the example's industry.
"""

import os

ENTRY = (
    "Formula: [Name], saw [specific trigger] at [Company] — want "
    "[measurable outcome] in [timeframe]? Example: Maya, saw "
    "Loopwork's pricing-page exit spike — want 12% fewer trial "
    "drop-offs in 30 days?"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert len(ENTRY.split()) < 40, len(ENTRY.split())
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
