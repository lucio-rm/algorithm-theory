"""
Computability Theory: Universal Turing Machine Simulator and Diagonalization.

Module: 03-beyond-tda/branches/14-computability-theory-and-mathematical-logic/turing_machine.py
Standard Library Only (Python 3).
"""

from __future__ import annotations
from typing import Dict, List, Optional, Set, Tuple


class TuringMachine:
    """
    Deterministic single-tape Turing Machine simulator.
    Tape is doubly-infinite, initialized with input string.
    """

    def __init__(
        self,
        states: Set[str],
        input_alphabet: Set[str],
        tape_alphabet: Set[str],
        transitions: Dict[Tuple[str, str], Tuple[str, str, str]],
        start_state: str,
        accept_state: str = "q_acc",
        reject_state: str = "q_rej",
        blank_symbol: str = "_"
    ) -> None:
        self.states: Set[str] = states
        self.input_alphabet: Set[str] = input_alphabet
        self.tape_alphabet: Set[str] = tape_alphabet
        self.transitions: Dict[Tuple[str, str], Tuple[str, str, str]] = transitions
        self.start_state: str = start_state
        self.accept_state: str = accept_state
        self.reject_state: str = reject_state
        self.blank_symbol: str = blank_symbol

    def run(self, input_string: str, max_steps: int = 10000) -> Tuple[bool, int, str]:
        """
        Simulates execution of TM on input_string.
        Returns (accepted, step_count, final_tape).
        """
        tape: Dict[int, str] = {i: ch for i, ch in enumerate(input_string)}
        head: int = 0
        state: str = self.start_state
        steps: int = 0

        while steps < max_steps:
            if state == self.accept_state:
                return True, steps, self._get_tape_str(tape)
            if state == self.reject_state:
                return False, steps, self._get_tape_str(tape)

            current_sym = tape.get(head, self.blank_symbol)
            key = (state, current_sym)

            if key not in self.transitions:
                return False, steps, self._get_tape_str(tape)

            next_state, write_sym, direction = self.transitions[key]
            tape[head] = write_sym
            state = next_state
            head += 1 if direction == "R" else -1
            steps += 1

        return False, steps, self._get_tape_str(tape)

    def _get_tape_str(self, tape: Dict[int, str]) -> str:
        if not tape:
            return ""
        min_idx = min(tape.keys())
        max_idx = max(tape.keys())
        return "".join(tape.get(i, self.blank_symbol) for i in range(min_idx, max_idx + 1))


def build_binary_incrementer() -> TuringMachine:
    """
    Constructs a TM that increments a binary number on tape by 1.
    Input: binary string (e.g. '101' -> 5)
    Output: binary string incremented by 1 (e.g. '110' -> 6)
    """
    transitions = {
        ("q0", "0"): ("q0", "0", "R"),
        ("q0", "1"): ("q0", "1", "R"),
        ("q0", "_"): ("q_carry", "_", "L"),
        ("q_carry", "1"): ("q_carry", "0", "L"),
        ("q_carry", "0"): ("q_done", "1", "L"),
        ("q_carry", "_"): ("q_done", "1", "L"),
        ("q_done", "0"): ("q_done", "0", "L"),
        ("q_done", "1"): ("q_done", "1", "L"),
        ("q_done", "_"): ("q_acc", "_", "R"),
    }
    return TuringMachine(
        states={"q0", "q_carry", "q_done", "q_acc", "q_rej"},
        input_alphabet={"0", "1"},
        tape_alphabet={"0", "1", "_"},
        transitions=transitions,
        start_state="q0",
        accept_state="q_acc",
        reject_state="q_rej"
    )


def _run_self_tests() -> None:
    inc_tm = build_binary_incrementer()

    acc, steps, tape = inc_tm.run("101")
    assert acc is True
    assert "110" in tape

    acc, steps, tape = inc_tm.run("111")
    assert acc is True
    assert "1000" in tape

    print("[OK] Computability Theory self-tests passed successfully.")


if __name__ == "__main__":
    _run_self_tests()
