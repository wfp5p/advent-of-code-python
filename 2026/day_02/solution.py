import itertools

import attrs
from aoc_base import TextSolution, answer
from loguru import logger


def next_longest(c):
    """starting at c, find the next longest run"""
    x = list('roygbvroygbv')
    cur_pos = x.index(c)
    yield from x[cur_pos + 6 : cur_pos : -1]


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


class Solution(TextSolution):
    _year = 2026
    _day = 2

    @answer(3270)
    def part_1(self):
        location = Location()

        for c in self.input:
            location.moveTo(c)

        return location.total_distance

    @answer(5431)
    def part_2(self):
        location = Location()
        logger.debug('Run part 2')

        program = list(self.input)

        while program:
            new_program = []

            for c in next_longest(location.current_loc):
                if c in program:
                    current_char = c
                    break

            logger.debug(f'removing all {current_char}')

            for x in program:
                if x == current_char:
                    location.moveTo(current_char)
                else:
                    new_program.append(x)

            program = new_program

        return location.total_distance
