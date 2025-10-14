from loguru import logger

from aoc_base import StrSplitSolution, answer


def my_hash(astr):
    v = 0
    for c in astr:
        v += ord(c)
        v *= 17
        v %= 256

    logger.debug(f'my_hash {astr} = {v}')

    return v


class Solution(StrSplitSolution):
    _year = 2023
    _day = 15

    separator = ','

    @answer((514394, None))
    def solve(self) -> tuple[int, int]:
        part_1 = 0
        for item in self.input:
            part_1 += my_hash(item)

        return (part_1, None)
