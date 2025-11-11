import re

import attrs

from aoc_base import StrSplitSolution, answer

FACTORS = {'A': 16807, 'B': 48271}


@attrs.define
class Gen:
    genID: str
    start_val: int
    val: int = 0

    def __attrs_post_init__(self):
        self.val = self.start_val

    def next_val(self):
        if self.val == 0:
            raise ValueError('Invalid for a zero value')

        self.val = (FACTORS[self.genID] * self.val) % 2147483647

        return self.val


def lower_16_bits(x):
    return x & 0xFFFF


class Solution(StrSplitSolution):
    _year = 2017
    _day = 15

    def __aoc_post_init__(self):
        self.gens = []

        for line in self.input:
            if m := re.search(r'^Generator (A|B) starts with (\d+)$', line):
                self.gens.append(Gen(m[1], int(m[2])))

    @answer((577, None))
    def solve(self) -> tuple[int, int]:
        part_1 = 0
        for _ in range(40_000_000):
            for x in self.gens:
                x.next_val()

            if lower_16_bits(self.gens[0].val) == lower_16_bits(self.gens[1].val):
                part_1 += 1

        return (part_1, None)
