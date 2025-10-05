import re

from more_itertools import windowed

from aoc_base import StrSplitSolution, answer

HN_RE = re.compile(r'\[([^\]]+)\]')


def supports_TLS(data):
    def has_ABBA(data):
        for x in windowed(data, 4):
            if x[0] == x[3] and x[1] == x[2] and x[0] != x[1]:
                return True
        return False

    hn_list = re.findall(HN_RE, data)
    for hn in hn_list:
        if has_ABBA(hn):
            return False

    o_list = re.sub(HN_RE, ':', data).split(':')
    return any(has_ABBA(x) for x in o_list)


class Solution(StrSplitSolution):
    _year = 2016
    _day = 7

    @answer((115, None))
    def solve(self) -> tuple[int, int]:
        part_1 = sum(supports_TLS(line) for line in self.input)

        return (part_1, None)
