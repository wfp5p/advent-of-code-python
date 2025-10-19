from functools import reduce
from itertools import batched, cycle, islice
from operator import xor

import attrs
from aoc_base import TextSolution, answer
from loguru import logger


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

    def part2(self):
        retval = ''
        for b in batched(self.knot, 16, strict=True):
            item = reduce(xor, b)
            retval += f'{item:02x}'
        return retval


class Solution(TextSolution):
    _year = 2017
    _day = 10

    @answer((54675, 'a7af2706aa9a09cf5d848c1e6605dd2a'))
    def solve(self) -> tuple[int, int]:
        if self.use_test_data:
            knot = Knot(5)
        else:
            knot = Knot(256)

        for x in self.input.split(','):
            knot.twist(int(x))

        logger.debug(knot.knot)
        part_1 = knot.part1()

        knot = Knot(256)

        part2_lengths = [ord(x) for x in self.input] + [17, 31, 73, 47, 23]

        for _ in range(64):
            for x in part2_lengths:
                knot.twist(x)

        part_2 = knot.part2()

        return (part_1, part_2)
