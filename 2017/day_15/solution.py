import re

import attrs
from aoc_base import StrSplitSolution, answer

FACTORS = {'A': 16807, 'B': 48271}
DIVS = {'A': 4, 'B': 8}


@attrs.define
class Gen:
    genID: str
    start_val: int
    val: int = 0

    def __attrs_post_init__(self):
        self.reset()

    def reset(self):
        self.val = self.start_val

    def next_val(self):
        if self.val == 0:
            raise ValueError('Invalid for a zero value')

        self.val = (FACTORS[self.genID] * self.val) % 2147483647

        return self.val

    def next_val2(self):
        while True:
            x = self.next_val()
            if x % DIVS[self.genID] == 0:
                return x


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

    @answer(577)
    def part_1(self):
        for x in self.gens:
            x.reset()

        part_1 = 0
        for _ in range(40_000_000):
            if lower_16_bits(self.gens[0].next_val()) == lower_16_bits(
                self.gens[1].next_val()
            ):
                part_1 += 1

        return part_1

    @answer(316)
    def part_2(self):
        for x in self.gens:
            x.reset()

        part_2 = 0
        for _ in range(5_000_000):
            if lower_16_bits(self.gens[0].next_val2()) == lower_16_bits(
                self.gens[1].next_val2()
            ):
                part_2 += 1

        return part_2
