import operator

import attrs
import pyparsing as pp
from aoc_base import StrSplitSolution, answer


@attrs.define
class Computer:
    acc: int = 2026

    def processLine(self, cmd):
        def compare_op(cstr):
            if cstr == '<':
                return operator.lt
            if cstr == '>':
                return operator.gt

            return None

        if (comp := compare_op(cmd.comp_op)) is not None and not comp(self.acc, int(cmd.comp_val)):
            return

        op = operator.add if cmd.math_op == '+' else operator.sub

        x = self.acc if cmd.x == 'acc' else int(cmd.x)
        y = self.acc if cmd.y == 'acc' else int(cmd.y)

        self.acc = op(x, y)


def makeParser():
    value = pp.Literal('acc') | pp.pyparsing_common.signed_integer
    x = value('x')
    y = value('y')
    math_op = pp.one_of('+ -')('math_op')

    if_statement = pp.Opt(
        'if acc' + pp.one_of('< >')('comp_op') + pp.pyparsing_common.signed_integer('comp_val')
    )

    return 'acc =' + x + math_op + y + if_statement


class Solution(StrSplitSolution):
    _year = 2026
    _day = 11

    @answer(49492139)
    def part_1(self):
        parser = makeParser()
        location = Computer()
        for line in self.input:
            location.processLine(parser.parse_string(line))

        return location.acc

    @answer(None)
    def part_2(self):
        pass
