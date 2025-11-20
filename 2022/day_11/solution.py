import operator
import re
from collections import deque
from collections.abc import Callable

import attrs
from loguru import logger

from aoc_base import StrSplitSolution, answer


def div3(_inst, _attrib, nv):
    return nv // 3


@attrs.define
class Item:
    value: int = attrs.field(converter=int, on_setattr=div3)


@attrs.define
class Monkey:
    name: str  # not used for anything
    operation: tuple[Callable, int]  # new = x <Callable> int
    divisor: int
    throw_dest: tuple[int, int]  # (trueMonkey, falseMonkey)
    items: deque[Item] = attrs.field(factory=deque)
    thrown: int = 0

    @classmethod
    def from_str(cls, s):
        def char_to_op(c):
            match c:
                case '+':
                    return operator.add
                case '-':
                    return operator.sub
                case '*':
                    return operator.mul
                case _:
                    raise ValueError

        mlist = [x.strip() for x in s.split('\n')]
        mname = mlist[0][:-1]

        m = re.search(r'Starting items: (.*)$', mlist[1])
        items = [Item(x) for x in m[1].split(',')]

        m = re.search(r'Operation: new = old (\S)\s(\S+)', mlist[2])
        if m[2] == 'old':
            m_op = (operator.pow, 2)
        else:
            m_op = (char_to_op(m[1]), int(m[2]))

        m = re.search(r'divisible by (\d+)', mlist[3])
        divisor = int(m[1])

        # going to fail if we have more than 9 monkeys
        throw_dest = (int(mlist[4][-1]), int(mlist[5][-1]))

        return cls(mname, m_op, divisor, throw_dest, deque(items))

    def catch_item(self, item):
        self.items.append(item)

    def throw_item(self, item):
        """run operation on item and set it's new value, return monkey destination"""

        def item_op(item):
            opt, y = self.operation
            return opt(item.value, y)

        item.value = item_op(item)

        if item.value % self.divisor == 0:
            return self.throw_dest[0]
        return self.throw_dest[1]

    def throw_all_items(self):
        def get_left_item():
            try:
                return self.items.popleft()
            except IndexError:
                return None

        while item := get_left_item():
            self.thrown += 1
            dest = self.throw_item(item)
            yield (dest, item)


@attrs.define
class Barrel:
    monkeys: list[Monkey] = attrs.field(factory=list)

    def throw_one(self, monkey_number):
        m = self.monkeys[monkey_number]
        for dest, item in m.throw_all_items():
            logger.debug(f'throw {item} to {dest}')
            self.monkeys[dest].catch_item(item)

    def run_cycle(self):
        for mnum in range(len(self.monkeys)):
            self.throw_one(mnum)


class Solution(StrSplitSolution):
    _year = 2022
    _day = 11

    separator = '\n\n'

    def __aoc_post_init__(self):
        self.barrel = Barrel([Monkey.from_str(m) for m in self.input])

    @answer((66124, None))
    def solve(self) -> tuple[int, int]:
        for _ in range(20):
            self.barrel.run_cycle()

        throws = [m.thrown for m in self.barrel.monkeys]
        throws.sort(reverse=True)
        part_1 = throws[0] * throws[1]

        return (part_1, None)
