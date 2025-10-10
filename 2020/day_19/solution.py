import re

from aoc_base import StrSplitSolution, answer


class Solution(StrSplitSolution):
    _year = 2020
    _day = 19

    separator = '\n\n'

    def __aoc_post_init__(self):
        self.messages = self.input[1].split('\n')

        self.rules = {}
        for line in self.input[0].split('\n'):
            m = re.search(r'^(\d+):\s+(.*)$', line)
            ruleNum, val = int(m[1]), m[2]

            if val[1] in 'ab':
                self.rules[ruleNum] = val[1]
            else:
                self.rules[ruleNum] = [
                    [int(x) for x in item.split()] for item in val.split('|')
                ]

    def mk_regexp(self, rule):
        val = self.rules[rule]

        if isinstance(val, str):
            return val

        alist = [''.join(self.mk_regexp(r) for r in x) for x in val]

        return rf'({"|".join(alist)})'

    @answer((147, None))
    def solve(self) -> tuple[int, int]:
        part_1 = 0
        r0 = rf'^{self.mk_regexp(0)}$'

        for line in self.messages:
            if re.search(r0, line):
                part_1 += 1

        return (part_1, None)
