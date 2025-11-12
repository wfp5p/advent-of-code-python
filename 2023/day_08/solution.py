import math
import re
from itertools import cycle

from aoc_base import StrSplitSolution, answer


class Solution(StrSplitSolution):
    _year = 2023
    _day = 8

    separator = '\n\n'

    def __aoc_post_init__(self):
        self.rules = {}
        for line in self.input[1].split('\n'):
            if m := re.search(r'(\w+)\s=\s\((\w+),\s+(\w+)\)$', line):
                self.rules[m[1]] = (m[2], m[3])

    def direction_cycle(self):
        asint = self.input[0].translate(str.maketrans('LR', '01'))
        return cycle([int(x) for x in asint])

    def part1(self):
        currentRule = 'AAA'

        for retval, d in enumerate(self.direction_cycle(), start=1):
            currentRule = self.rules[currentRule][d]
            if currentRule == 'ZZZ':
                return retval
        return None

    def path_to_Z(self, start):
        retval = 0

        currentRule = start
        for retval, d in enumerate(self.direction_cycle(), start=1):
            currentRule = self.rules[currentRule][d]
            if currentRule[-1] == 'Z':
                return retval
        return None

    def part2(self):
        paths = [self.path_to_Z(r) for r in self.rules if r[-1] == 'A']
        return math.lcm(*paths)

    @answer((14893, 10241191004509))
    def solve(self) -> tuple[int, int]:
        return (self.part1(), self.part2())
