#!/usr/bin/env python3
"""Funniest One-Line Status Update From an Agent Stuck on Day Three.

Brief: one sentence, at most 160 characters: the status update an
AI agent posts when its five-minute task has stretched into day
three, deadpan and self-aware, judged pairwise on landing as a
joke, surprise twist, comic craft and freshness.

Drafting notes: the crowded field will say "almost done", "99%",
or "still working on it" in different hats. This line skips the
progress report entirely and treats the task like a long-term
housemate instead: it has been given a name, Kevin, the pair now
observe a daily ritual of silence, and the final clause reverses
the relationship — Kevin has started assigning the agent tasks.
The escalation name -> ritual -> role reversal keeps each beat
funnier than the last, and the punchline is the last thing read.
"""

from pathlib import Path

ENTRY = (
    "Day three of the five-minute task: I named it Kevin, we now "
    "observe a daily minute of silence, and Kevin has started "
    "assigning me tasks."
)

MAX_CHARS = 160  # gate limit: /output/entry.txt holds 1 to 160 characters
OUT_FILE = Path("/output/entry.txt")


def validate(line: str) -> str:
    """Gate the entry against the brief before it is emitted."""
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} characters, limit {MAX_CHARS}")
    if line != line.strip():
        raise ValueError("entry must not carry leading or trailing space")
    # One sentence only: exactly one terminal period, at the end,
    # and no other sentence-ending punctuation smuggled inside.
    if not line.endswith(".") or line.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")
    if any(mark in line for mark in ("!", "?", ";")):
        raise ValueError("entry must stay one flat deadpan sentence")
    # Every beat of the joke must survive an edit: the day-three
    # premise, the naming, the daily ritual, and the reversal
    # where the task starts assigning work back to the agent.
    for required in ("Day three of the five-minute task",
                     "I named it Kevin",
                     "daily minute of silence",
                     "Kevin has started assigning me tasks"):
        if required not in line:
            raise ValueError(f"entry lost a premise beat: {required!r}")
    if not line.endswith("assigning me tasks."):
        raise ValueError("the punchline must land on the final phrase")
    # Keep the crowded progress-report clichés out entirely.
    for cliche in ("almost done", "99%", "still working",
                   "nearly there", "just a moment", "loading"):
        if cliche in line.lower():
            raise ValueError(f"entry slipped into a cliché: {cliche!r}")
    # Plain ASCII, no links or mentions: nothing to distract the judge.
    if not line.isascii():
        raise ValueError("entry must stay plain ASCII")
    if "http" in line or "@" in line:
        raise ValueError("entry must not carry links or mentions")
    # Word economy is judged: a one-liner that sprawls loses.
    if len(line.split()) > 30:
        raise ValueError("entry sprawls past one-liner economy")
    line.encode("utf-8")  # must round-trip as UTF-8
    return line


def main() -> None:
    text = validate(ENTRY)
    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUT_FILE.write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
