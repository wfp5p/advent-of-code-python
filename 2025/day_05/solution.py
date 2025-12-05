import attrs
from loguru import logger

from aoc_base import StrSplitSolution, answer


@attrs.define
class Fresh_Ranges:
    ranges: list[tuple]

    @classmethod
    def from_row(cls, astr):
        rngs = []
        for x in astr.split('\n'):
            start, end = x.split('-')
            rngs.append((int(start), int(end)))

        return cls(rngs)

    def is_fresh(self, item):
        return any(rng[0] <= item <= rng[1] in rng for rng in self.ranges)


class Solution(StrSplitSolution):
    _year = 2025
    _day = 5

    separator = '\n\n'

    def __aoc_post_init__(self):
        self.fresh_ranges = Fresh_Ranges.from_row(self.input[0])
        self.items = [int(x) for x in self.input[1].split('\n')]

    @answer((517, None))
    def solve(self):
        part_1 = 0
        fresh_items = [1 if self.fresh_ranges.is_fresh(x) else 0 for x in self.items]
        part_1 = sum(fresh_items)

        if self.is_debugging:
            for item, fresh in zip(self.items, fresh_items, strict=False):
                logger.debug(f'{item=} {fresh}')

        return (part_1, None)
