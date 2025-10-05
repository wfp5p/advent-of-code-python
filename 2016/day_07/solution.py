import re

from aoc_base import StrSplitSolution, answer
from more_itertools import windowed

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


def supports_SSL(data):
    def make_BAB_set(alist):
        bab = set()
        for astr in alist:
            for x in windowed(astr, 3):
                if x[0] == x[2] and x[0] != x[1]:
                    babstr = x[1] + x[0] + x[1]
                    bab.add(babstr)
        return bab

    hn_list = re.findall(HN_RE, data)
    sa_list = re.sub(HN_RE, ':', data).split(':')

    bab_set = make_BAB_set(sa_list)

    if not bab_set:
        return False

    for hn in hn_list:
        for bab in bab_set:
            if hn.count(bab):
                return True

    return False


class Solution(StrSplitSolution):
    _year = 2016
    _day = 7

    @answer((115, 231))
    def solve(self) -> tuple[int, int]:
        part_1 = sum(supports_TLS(line) for line in self.input)

        part_2 = sum(supports_SSL(line) for line in self.input)

        return (part_1, part_2)
