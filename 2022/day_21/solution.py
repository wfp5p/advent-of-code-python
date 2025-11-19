import operator
import re
from collections.abc import Callable

import attrs
from attrs.converters import optional

from aoc_base import StrSplitSolution, answer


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


class Solution(StrSplitSolution):
    _year = 2022
    _day = 21

    def __aoc_post_init__(self):
        self.monkeys = MonkeyDict()
        for m in self.input:
            self.monkeys.add_monkey_from_str(m)

    @answer((121868120894282, None))
    def solve(self) -> tuple[int, int]:
        part_1 = int(self.monkeys.monkey_value('root'))

        return (part_1, None)
