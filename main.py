"""Best AI Shorts Formula — Lock Hook, Caption & Retention.

Writes one repeatable AI Shorts formula, at most 280 characters,
to /output/entry.txt. The formula names the hook template for the
first two seconds, the caption system, the retention beat map
applied to the example Short, and the tool chain.

The output gate requires /output/entry.txt to hold UTF-8 text of
1 to 280 characters, not only whitespace, so this program writes
exactly the formula, with no trailing newline, and asserts the
length before writing so a drifted formula fails loudly.
"""

import os

FORMULA = (
    "Hook 0-2s: alarm 06:00, balance moved overnight—"
    "'My AI traded while I slept.' "
    "Captions word-by-word, bold yellow top-third, highlight $ and times. "
    "Beats: 02:00/03:30/05:00 one line each, then the failure, "
    "end balance + tomorrow's question. "
    "Tools: Veo 3.1, ElevenLabs, CapCut."
)


def main() -> None:
    formula = FORMULA.strip()
    assert 1 <= len(formula) <= 280, len(formula)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(formula)


if __name__ == "__main__":
    main()
