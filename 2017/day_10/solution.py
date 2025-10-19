from itertools import cycle, islice

import attrs
from loguru import logger

from aoc_base import IntSplitSolution, answer


@attrs.define
class Knot:
    knot_size: int
    cpos: int = attrs.field(init=False, default=0)
    ssize: int = attrs.field(init=False, default=0)
    knot: list[int] = attrs.field(init=False, factory=list)

    def __attrs_post_init__(self):
        self.knot = list(range(self.knot_size))

    def twist(self, length):
        items = list(islice(cycle(self.knot), self.cpos, self.cpos + length))

        idx = self.cpos
        while items:
            self.knot[idx] = items.pop()
            idx += 1
            idx %= self.knot_size

        self.cpos += length + self.ssize
        self.cpos %= self.knot_size
        self.ssize += 1

    def part1(self):
        return self.knot[0] * self.knot[1]


class Solution(IntSplitSolution):
    _year = 2017
    _day = 10

    separator = ','

    @answer((54675, None))
    def solve(self) -> tuple[int, int]:
        if self.use_test_data:
            knot = Knot(5)
        else:
            knot = Knot(256)

        logger.debug(knot.knot)

        for x in self.input:
            knot.twist(x)
            logger.debug(knot.knot)

        part_1 = knot.part1()

        return (part_1, None)
