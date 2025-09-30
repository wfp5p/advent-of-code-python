from itertools import batched

from aoc_base import StrSplitSolution, answer
from loguru import logger


def checksum(astr):
    retval = ''
    logger.debug(f'checksum pass for {astr}')

    for p in batched(astr, 2):
        retval += '1' if p[0] == p[1] else '0'

    logger.debug(f'checksum {retval}')

    if len(retval) % 2:
        return retval

    return checksum(retval)


class Solution(StrSplitSolution):
    _year = 2016
    _day = 16

    @answer(('10100101010101101', None))
    def solve(self) -> tuple[int, int]:
        trans = str.maketrans('10', '01')

        data = self.input[0]
        diskLength = int(self.input[1])

        while len(data) < diskLength:
            logger.debug(f'{data=}')
            data = data + '0' + data[::-1].translate(trans)

        logger.debug(f'{data[:diskLength]=}')

        part_1 = checksum(data[:diskLength])

        return (part_1, None)
