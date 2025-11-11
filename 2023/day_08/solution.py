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

    @answer((14893, None))
    def solve(self) -> tuple[int, int]:
        part_1 = 0

        currentRule = 'AAA'

        for d in self.direction_cycle():
            currentRule = self.rules[currentRule][d]
            part_1 += 1
            if currentRule == 'ZZZ':
                break

        return (part_1, None)
