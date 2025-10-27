import re

from aoc_base import StrSplitSolution, answer
from loguru import logger


def expand(line):
    retval = ''
    if m := re.search(r'\((\d+)x(\d+)\)', line):
        numchars, repeats = int(m[1]), int(m[2])

        retval = line[: m.start()]
        endpoint = m.end() + numchars
        for _ in range(repeats):
            retval += line[m.end() : endpoint]
        retval += expand(line[endpoint:])
        return retval

    return line


def expand2(line):
    retval = ''
    if m := re.search(r'\((\d+)x(\d+)\)', line):
        numchars, repeats = int(m[1]), int(m[2])

        retval = line[: m.start()]
        endpoint = m.end() + numchars
        for _ in range(repeats):
            retval += expand2(line[m.end() : endpoint])
        retval += expand2(line[endpoint:])
        return retval

    return line


class Solution(StrSplitSolution):
    _year = 2016
    _day = 9

    @answer((123908, 10755693147))
    def solve(self) -> tuple[int, int]:
        part_1 = None
        part_2 = None
        if self.use_test_data:
            for line in self.input:
                logger.debug(f'{line=}')
                expanded = expand(line)
                expanded2 = expand2(line)
                logger.debug(f'{line=} {len(expanded2)=}')
        else:
            expanded = expand(self.input[0])
            part_1 = len(expanded)

            expanded = expand2(self.input[0])
            part_2 = len(expanded)

        return (part_1, part_2)
