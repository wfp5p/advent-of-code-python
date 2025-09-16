import regex as re
from aoc_base import StrSplitSolution, answer
from loguru import logger

numbers = [
    '\\d',
    'one',
    'two',
    'three',
    'four',
    'five',
    'six',
    'seven',
    'eight',
    'nine',
]
numbers_capture = '|'.join(numbers)


def addPair(data, *, Numbers=False) -> str:

    def mValue(v):
        if v.isdigit():
            return v
        return str(numbers.index(v))

    if not Numbers:
        restr = r'(\d)'
    else:
        restr = rf'({numbers_capture})'

    m = re.findall(restr, data, overlapped=True)
    if not m:
        logger.error(f'{data=} {m=} {restr=}')
        return 0

    logger.debug(f'{m[0]=} {m[-1]=}')
    logger.debug(f'{mValue(m[0])=} {mValue(m[-1])=}')

    return int(mValue(m[0]) + mValue(m[-1]))


class Solution(StrSplitSolution):
    _year = 2023
    _day = 1

    @answer((55538, 54875))
    def solve(self) -> tuple[int, int]:
        part_1 = 0
        part_2 = 0
        for row in self.input:
            logger.debug(f'{row=}')
            part_1 += addPair(row)
            part_2 += addPair(row, Numbers=True)

        return (part_1, part_2)
