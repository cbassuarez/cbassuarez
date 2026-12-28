"""Three settings of a name for sixty comparisons.

    ^   lift       a different sequence of pitches
    ~   turn       same pitches in order, different timing
    =   stay       the same performance
    .   stay       the earlier keys went unread

Run this file to read the names in a terminal. To check the typesetting
against a local ContinuoNet run, pass the path to 167-returns.json.gz
from pretrain/round167/returns167.py as the first argument.
"""

import gzip
import json
import sys

name = "seba stia nsua rezs olis"
typecase = (
       "^^^. =^^= ^=^= =^^= ^^^.",
       "^=^. =^== ==^~ ^^== ^^~=",
       "^^^= =^== =~=. ^=^= ^^^=",
)


def mark(trial):
    a, b = trial["current"], trial["without"]
    for key in ("seed", "score", "role", "pause", "bass"):
        if a[key] != b[key]:
            raise ValueError(f"unpaired readings at {key}")
    if not any(reply for _, _, reply in a["queries"]):
        if a["notes"] != b["notes"]:
            raise ValueError("the reading changed without a lookup")
        return "."
    if a["notes"] == b["notes"]:
        return "="
    pitches = lambda take: [note[2] for note in take["notes"]]
    return "~" if pitches(a) == pitches(b) else "^"


def set_line(rows, middle):
    passages = ("perch", "lever", "keys", "shade", "return")
    return " ".join(
        "".join(mark(rows[f"{passage}-{middle}-{k}"]) for k in range(4))
        for passage in passages
    )


if __name__ == "__main__":
    if len(sys.argv) > 1:
        with gzip.open(sys.argv[1]) as file:
            rows = json.load(file)["rows"]
        if len(rows) != 60 or tuple(set_line(rows, i) for i in range(3)) != typecase:
            raise SystemExit("The comparison and the type disagree.")
    for line in typecase:
        print(name, line, "", sep="\n")
