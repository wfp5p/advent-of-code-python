import operator
import re

import attrs
from aoc_base import StrSplitSolution, answer


@attrs.define
class Computer:
    acc: int = 2026

    def processDict(self, cmd: dict):
        if cmd['comp']:
            if cmd['comp'] == '<':
                comp = operator.lt
            else:
                comp = operator.gt

            if not comp(self.acc, int(cmd['compval'])):
                return

        if cmd['op'] == '+':
            op = operator.add
        else:
            op = operator.sub

        x = self.acc if cmd['x1'] == 'acc' else int(cmd['x1'])
        y = self.acc if cmd['x2'] == 'acc' else int(cmd['x2'])

        self.acc = op(x, y)


class Solution(StrSplitSolution):
    _year = 2026
    _day = 11

    @answer(49492139)
    def part_1(self):
        regexp = re.compile(
            r'^acc = (?P<x1>acc|-?(\d+)) (?P<op>[+-]) (?P<x2>acc|-?(\d+))'
            r'( if acc (?P<comp>[<>]) (?P<compval>-?(\d+)))?'
        )
        location = Computer()
        for line in self.input:
            if m := regexp.search(line):
                location.processDict(m.groupdict())

        return location.acc

    @answer(None)
    def part_2(self):
        pass
