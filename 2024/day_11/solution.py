import attrs
from loguru import logger

from aoc_base import IntSplitSolution, answer


@attrs.frozen
class Stone:
    value: int = attrs.field(converter=int)

    def blink(self):
        if self.value == 0:
            return [Stone(1)]

        astr = str(self.value)
        div, mod = divmod(len(astr), 2)
        if mod == 0:
            return [Stone(astr[:div]), Stone(astr[div:])]

        return [Stone(self.value * 2024)]


class Solution(IntSplitSolution):
    _year = 2024
    _day = 11
    separator = ' '

    @answer((194557, None))
    def solve(self):

        stones = [Stone(x) for x in self.input]

        for _ in range(25):
            new_stones = []
            for stone in stones:
                new_stones.extend(stone.blink())
            stones = new_stones
            logger.debug(f'{stones}')

        part_1 = len(stones)

        return (part_1, None)
