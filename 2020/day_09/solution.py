from aoc_base import IntSplitSolution, answer

import attrs
from collections import deque
from itertools import permutations

@attrs.define
class XMAS:
    bsize: int = attrs.field(default=25)
    D: deque[int] = attrs.field(init=False, factory=deque)

    def __attrs_post_init__(self):
        self.D = deque(maxlen=self.bsize)

    def valid(self, x):
        """return True if x is valid for next position"""
        if len(self.D) < self.bsize:
            return True

        for p in permutations(set(self.D), 2):
            if p[0] + p[1] == x:
                return True

        return False

    def add_if_valid(self, x):
        if self.valid(x):
            self.D.append(x)
            return True
        return False

class Solution(IntSplitSolution):
    _year = 2020
    _day = 9

    @answer((90433990, None))
    def solve(self) -> tuple[int, int]:
        part_1 = None

        if self.use_test_data:
            xm = XMAS(5)
        else:
            xm = XMAS(25)

        for x in self.input:
            if not xm.add_if_valid(x):
                part_1 = x
                break

        return (part_1, None)
