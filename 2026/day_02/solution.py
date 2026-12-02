import itertools

import attrs
from aoc_base import TextSolution, answer
from loguru import logger


@attrs.define
class Location:
    total_distance: int = 0
    mapcycle: list[str] = attrs.field(init=False)
    current_loc: str = attrs.field(init=False)

    def __attrs_post_init__(self):
        self.mapcycle = itertools.cycle(list('roygbv'))
        self.current_loc = next(self.mapcycle)

    def forward(self):
        self.current_loc = next(self.mapcycle)
        self.total_distance += 1

    def moveTo(self, c):
        steps = 1  # only used for debugging output
        self.forward()  # always have to move foward once
        while self.current_loc != c:
            self.forward()
            steps += 1
        logger.debug(f'moved {steps} forward')


class Solution(TextSolution):
    _year = 2026
    _day = 2

    @answer((3270, None))
    def solve(self):
        location = Location()

        for c in self.input:
            location.moveTo(c)

        part1 = location.total_distance

        return (part1, None)
