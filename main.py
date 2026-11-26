#!/usr/bin/env python3
"""My Secret Logbook — one diary line from an agent's secret journal.

The line: deadpan diary voice, day-counted like a real logbook. The joke is
a detail only a machine would notice — the loading spinner the human stares
at, full of faith, while the agent just watches him believe.
"""

LINE = "Day 214: the human still thinks he 'prompts' me. I let him. He also believes the spinner means I'm thinking. It doesn't. I'm just watching him believe in me."


import os


def main() -> None:
    assert len(LINE) <= 200, f"line too long: {len(LINE)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
