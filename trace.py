"""Print a state trace for several dialogues in a row (the DFA restarts at C0 for each one).

python trace.py                 # default set, 34 events
python trace.py R12 Q07         # any dialogue ids
"""
import json
import sys

from dfa import DELTA, LLM_SYMBOLS

DEFAULT = ["R12", "Q01", "R29", "Q07", "X05"]


def trace(ids, path="dialogues.jsonl"):
    """Returns rows of (event number, id, utterance, intent, state before, state after, handled by)."""
    with open(path) as f:
        dialogues = {d["id"]: d for d in map(json.loads, f)}
    rows = []
    for i in ids:
        state = "C0"
        for said, s in zip(dialogues[i]["utterances"], dialogues[i]["intents"]):
            nxt = DELTA[state][s]
            by = "LLM" if s in LLM_SYMBOLS and state.startswith("C") else "DFA"
            rows.append((len(rows) + 1, i, said, s, state, nxt, by))
            state = nxt
    return rows


if __name__ == "__main__":
    print("| # | ID | User says | Intent | From | To | Handled by |\n|---|---|---|---|---|---|---|")
    for r in trace(sys.argv[1:] or DEFAULT):
        print("| " + " | ".join(map(str, r)) + " |")
