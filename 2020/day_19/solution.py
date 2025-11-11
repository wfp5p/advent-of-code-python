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

    def mk_regexp(self, rule, *, part2=False):
        if part2 and (rule in {8, 11}):
            a = self.mk_regexp(42, part2=True)

            if rule == 8:
                return rf'({a})+'

            if rule == 11:
                b = self.mk_regexp(31, part2=True)

                alist = [f'{a}{{{r}}}{b}{{{r}}}' for r in range(1, 51)]

                return rf'({"|".join(alist)})'

        val = self.rules[rule]

        if isinstance(val, str):
            return val

        alist = [''.join(self.mk_regexp(r, part2=part2) for r in x) for x in val]

        return rf'({"|".join(alist)})'

    @answer((147, 263))
    def solve(self) -> tuple[int, int]:
        part_1 = 0
        part_2 = 0

        r1 = rf'^{self.mk_regexp(0)}$'
        r2 = rf'^{self.mk_regexp(0, part2=True)}$'

        for line in self.messages:
            if re.search(r1, line):
                part_1 += 1

            if re.search(r2, line):
                part_2 += 1

        return (part_1, part_2)
