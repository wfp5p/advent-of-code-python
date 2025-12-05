import attrs
from aoc_base import StrSplitSolution, answer
from loguru import logger


@attrs.define(frozen=True, order=True)
class Rng:
    start: int
    end: int

    def overlap(self, other):
        rng = self.as_range()

        return other.start in rng or other.end in rng

    def as_range(self):
        return range(self.start, self.end + 1)

    def size(self):
        return self.end - self.start + 1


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

    def combine_ranges(self):
        rngs = [Rng(x[0], x[1]) for x in self.ranges]
        rngs.sort()

        new_rngs = [rngs[0]]
        idx = 0

        for r in rngs[1:]:
            if new_rngs[idx].overlap(r):
                c = new_rngs[idx]
                new_rngs[idx] = Rng(min(c.start, r.start), max(c.end, r.end))
            else:
                new_rngs.append(r)
                idx += 1

        return new_rngs


class Solution(StrSplitSolution):
    _year = 2025
    _day = 5

    separator = '\n\n'

    def __aoc_post_init__(self):
        self.fresh_ranges = Fresh_Ranges.from_row(self.input[0])
        self.items = [int(x) for x in self.input[1].split('\n')]

    @answer((517, 336173027056994))
    def solve(self):
        part_1 = 0
        fresh_items = [1 if self.fresh_ranges.is_fresh(x) else 0 for x in self.items]
        part_1 = sum(fresh_items)

        if self.is_debugging:
            for item, fresh in zip(self.items, fresh_items, strict=False):
                logger.debug(f'{item=} {fresh}')

        all_ranges = self.fresh_ranges.combine_ranges()
        part_2 = sum(x.size() for x in all_ranges)

        return (part_1, part_2)
