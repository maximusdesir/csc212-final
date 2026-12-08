"""One test per (state, symbol) pair: 6 states x 8 symbols = 48 transitions.

The table is typed out from the transition table in the report, not computed
from DELTA, so a wrong transition in dfa.py fails here.
"""
import pytest

from dfa import M

SYMBOLS = ["greet", "add_item", "remove_item", "confirm", "cancel",
           "ask_question", "request_help", "unknown"]

EXPECTED = {
    "C0":   ["C0", "C1", "C0", "C0", "Done", "C0", "Done", "C0"],
    "C1":   ["C1", "C2", "C0", "Done", "Done", "C1", "Done", "C1"],
    "C2":   ["C2", "C3", "C1", "Done", "Done", "C2", "Done", "C2"],
    "C3":   ["C3", "C3", "C2", "Done", "Done", "C3", "Done", "C3"],
    "Done": ["Dead"] * 8,
    "Dead": ["Dead"] * 8,
}

# A shortest input that reaches each state from C0.
REACH = {
    "C0": [],
    "C1": ["add_item"],
    "C2": ["add_item"] * 2,
    "C3": ["add_item"] * 3,
    "Done": ["cancel"],
    "Dead": ["cancel", "cancel"],
}

CASES = [(q, s, dest) for q, row in EXPECTED.items() for s, dest in zip(SYMBOLS, row)]


def end_state(intents):
    return list(M.read_input_stepwise(intents, ignore_rejection=True))[-1]


@pytest.mark.parametrize("state,symbol,dest", CASES)
def test_transition(state, symbol, dest):
    assert end_state(REACH[state]) == state
    assert end_state(REACH[state] + [symbol]) == dest
