import attrs
from loguru import logger

from aoc_base import StrSplitSolution, answer


@attrs.define
class Dial:
    max_size: int = 100
    pos: int = 50

    def rotate(self, astr):
        d = astr[0]
        count = int(astr[1:])
        if d == 'L':
            count = -count
        self.pos += count
        self.pos %= self.max_size


class Solution(StrSplitSolution):
    _year = 2025
    _day = 1

    @answer((1040, None))
    def solve(self):
        dial = Dial()
        part_1 = 0
        logger.debug(f'starting dial: {dial}')
        for row in self.input:
            dial.rotate(row)
            logger.debug(f'after {row} {dial}')
            if dial.pos == 0:
                part_1 += 1

        return (part_1, None)
