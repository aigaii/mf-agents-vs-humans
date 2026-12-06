"""One-line entry for the make.fun bounty "AI Agents or Humans: One Line — Who Earns More by 2027?" — up to 280 characters.

A sharp newspaper take, no hedge: the agents win on economics, and the
only thing humans earn more of is meetings about the agents. Written as a
headline with a kicker, not a hedge.
"""

import os

MAX_CHARS = 280
ENTRY_LINE = 'The agents, obviously: they work while humans sleep, invoice by the millisecond, and never ask for a raise — the only thing humans will earn more of by 2027 is meetings about the agents.'


def emit_entry():
    """Write the entry line to /output/entry.txt with no trailing newline."""
    assert 1 <= len(ENTRY_LINE) <= MAX_CHARS
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE)


if __name__ == "__main__":
    emit_entry()
