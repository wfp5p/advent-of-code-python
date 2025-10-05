from loguru import logger

from aoc_base import StrSplitSolution, answer


def count_chars(data):
    str_len = len(data)
    if str_len == 2:  # it must be empty string
        return 2

    total_chars = 0
    idx = 1

    while idx < len(data) - 1:
        logger.debug(f'{idx=} {data[idx]=}')

        if data[idx] == '\\':
            if data[idx + 1] == 'x':  # hex char
                idx += 3
            else:  # escape 1 char
                idx += 1

        idx += 1
        total_chars += 1

    return str_len - total_chars


class Solution(StrSplitSolution):
    _year = 2015
    _day = 8

    @answer((1350, None))
    def solve(self) -> tuple[int, int]:
        part_1 = 0
        for line in self.input:
            part_1 += count_chars(line)

        return (part_1, None)
