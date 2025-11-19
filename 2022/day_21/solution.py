import operator
import re
from collections.abc import Callable

import attrs
from aoc_base import StrSplitSolution, answer
from attrs.converters import optional


@attrs.define
class Monkey:
    name: str
    value: int | None = attrs.field(kw_only=True, converter=optional(int), default=None)
    formula: tuple[Callable, str, str] | None = attrs.field(kw_only=True, default=None)

    @classmethod
    def from_str(cls, astr):
        m = re.search(r'^(\S+):\s+(.*)$', astr)
        name, remain = m[1], m[2]
        try:
            return cls(name, value=int(remain))
        except ValueError:
            pass

        m = re.search(r'^(\S+)\s+([+-/*])\s+(\S+)', remain)
        match m[2]:
            case '+':
                op = operator.add
            case '-':
                op = operator.sub
            case '*':
                op = operator.mul
            case '/':
                op = operator.truediv

        return cls(name, formula=(op, m[1], m[3]))


@attrs.define
class MonkeyDict:
    mdict: dict = attrs.field(factory=dict)

    def add_monkey_from_str(self, astr):
        mk = Monkey.from_str(astr)
        self.mdict[mk.name] = mk

    def monkey_value(self, mname):
        mk = self.mdict[mname]

        if mk.value is not None:
            return mk.value

        opt, x, y = mk.formula

        return opt(self.monkey_value(x), self.monkey_value(y))

    def part2_setup(self):
        f = self.mdict['root'].formula
        self.mdict['root'].formula = (operator.sub, f[1], f[2])

    def set_humn(self, newval):
        self.mdict['humn'].value = newval


class Solution(StrSplitSolution):
    _year = 2022
    _day = 21

    def __aoc_post_init__(self):
        self.monkeys = MonkeyDict()
        for m in self.input:
            self.monkeys.add_monkey_from_str(m)

    def bsearch(self, *, reverse=False):
        """binary search for part 2"""

        rev_comp = operator.gt
        if reverse:
            rev_comp = operator.lt

        result = None
        bottom = 0
        top = 2**64

        while bottom < top:
            lastV = (bottom, top)
            guess = int((bottom + top) // 2)
            self.monkeys.set_humn(guess)
            result = self.monkeys.monkey_value('root')

            if abs(result) < 0.1:
                return guess

            if rev_comp(result, 0):
                bottom = guess
            else:
                top = guess

            if (bottom, top) == lastV:  # bail out if we aren't converging
                break

        if not reverse:
            return self.bsearch(reverse=True)

        return None

    @answer((121868120894282, 3582317956029))
    def solve(self) -> tuple[int, int]:
        part_1 = int(self.monkeys.monkey_value('root'))

        self.monkeys.part2_setup()

        part_2 = self.bsearch()

        return (part_1, part_2)
