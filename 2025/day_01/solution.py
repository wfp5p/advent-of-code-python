import attrs
from aoc_base import StrSplitSolution, answer
from loguru import logger


@attrs.define
class Dial:
    max_size: int = 100
    pos: int = 50
    zc: int = 0

    def rotate(self, astr):
        d = astr[0]
        count = int(astr[1:])
        crossings, dist = divmod(count, self.max_size)

        self.zc += crossings

        if d == 'L':
            if self.pos == 0:
                self.pos = self.max_size
            self.pos -= dist
        else:
            self.pos += dist

        div, self.pos = divmod(self.pos, self.max_size)

        if div != 0 or self.pos == 0:
            self.zc += 1


class Solution(StrSplitSolution):
    _year = 2025
    _day = 1

    @answer((1040, 6027))
    def solve(self):
        dial = Dial()

        part_1 = 0

        for row in self.input:
            dial.rotate(row)
            logger.debug(f'after {row} {dial}')

            if dial.pos == 0:
                part_1 += 1

        part_2 = dial.zc

        return (part_1, part_2)
