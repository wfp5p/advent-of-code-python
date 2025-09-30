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

    def fill_disk(self, diskLength=None):
        trans = str.maketrans('10', '01')
        data = self.input[0]

        if not diskLength:
            diskLength = int(self.input[1])

        while len(data) < diskLength:
            logger.debug(f'{data=}')
            data = data + '0' + data[::-1].translate(trans)

            logger.debug(f'{data[:diskLength]=}')

        return checksum(data[:diskLength])

    @answer(('10100101010101101', '01100001101101001'))
    def solve(self) -> tuple[int, int]:
        part_1 = self.fill_disk()
        part_2 = self.fill_disk(35651584)

        return (part_1, part_2)
