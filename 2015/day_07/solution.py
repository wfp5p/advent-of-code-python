import operator
import re
from functools import cache

from aoc_base import StrSplitSolution, answer

OPDICT = {
    'AND': operator.and_,
    'OR': operator.or_,
    'RSHIFT': operator.rshift,
    'LSHIFT': operator.lshift,
}

wires = {}


@cache
def getValue(dest):
    if dest.isdigit():  # dest is a bare number, stop the recursion
        return int(dest)

    expr = wires[dest]

    match len(expr):
        case 1:
            return getValue(expr[0])
        case 2:  # can only be a NOT
            return ~getValue(expr[1])
        case 3:
            return OPDICT[expr[1]](getValue(expr[0]), getValue(expr[2]))


class Solution(StrSplitSolution):
    _year = 2015
    _day = 7

    @answer((16076, 2797))
    def solve(self):

        pattern = re.compile(r'^(?P<operation>.+)\s+->\s+(?P<dest>\S+)$')

        for line in self.input:
            if m := pattern.search(line):
                wires[m['dest']] = m['operation'].split()

        part1 = getValue('a')

        wires['b'] = [str(part1)]
        getValue.cache_clear()

        part2 = getValue('a')

        return (part1, part2)
