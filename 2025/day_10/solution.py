import re
from itertools import combinations_with_replacement

import attrs

from aoc_base import StrSplitSolution, answer


@attrs.define
class Button:
    target: tuple
    wiring: tuple
    joltage: tuple
    state: list = attrs.field(init=False, factory=list)

    def __attrs_post_init__(self):
        self.clear_state()

    @classmethod
    def from_row(cls, row):
        m = re.search(r'^\[(\S+)\]\s+(\(.*\))\s+({\S+})', row)
        target = tuple(c == '#' for c in m[1])

        wiring = []
        for w in m[2].split():
            toggles = [False] * len(target)
            for x in w[1:-1].split(','):
                toggles[int(x)] = True
            wiring.append(tuple(toggles))
        wiring = tuple(wiring)

        joltage = tuple(int(x) for x in m[3][1:-1].split(','))

        return cls(target, wiring, joltage)

    def clear_state(self):
        self.state = [False] * len(self.target)

    @property
    def target_string(self):
        return ''.join(['#' if c is True else '.' for c in self.target])

    @property
    def state_string(self):
        return ''.join(['#' if c is True else '.' for c in self.state])

    def correct(self):
        return self.target == tuple(self.state)

    def toggle(self, button_wiring):
        for idx, change in enumerate(button_wiring):
            if change:
                self.state[idx] = not self.state[idx]

    def press_button(self, button_number):
        self.toggle(self.wiring[button_number])


class Solution(StrSplitSolution):
    _year = 2025
    _day = 10

    def __aoc_post_init__(self):
        self.buttons = [Button.from_row(row) for row in self.input]

    @answer((475, None))
    def solve(self):
        part_1 = 0
        for b in self.buttons:
            size = 0
            while not b.correct():
                size += 1
                for seq in combinations_with_replacement(b.wiring, size):
                    b.clear_state()
                    for w in seq:
                        b.toggle(w)
                    if b.correct():
                        break
            part_1 += size

        return (part_1, None)
