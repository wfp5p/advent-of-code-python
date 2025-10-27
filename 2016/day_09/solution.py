import re

from loguru import logger

from aoc_base import StrSplitSolution, answer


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


class Solution(StrSplitSolution):
    _year = 2016
    _day = 9

    @answer((123908, None))
    def solve(self) -> tuple[int, int]:
        part_1 = 0
        if self.use_test_data:
            for line in self.input:
                logger.debug(f'{line=}')
                expanded = expand(line)
                logger.debug(f'{expanded=} {len(expanded)=}')
        else:
            expanded = expand(self.input[0])
            part_1 = len(expanded)

        return (part_1, None)
