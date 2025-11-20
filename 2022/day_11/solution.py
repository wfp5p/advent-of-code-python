import operator
import re
from collections import deque
from collections.abc import Callable
from functools import reduce

import attrs
from aoc_base import StrSplitSolution, answer
from loguru import logger


@attrs.define
class Item:
    value: int = attrs.field(converter=int)


@attrs.define
class Monkey:
    name: str  # not used for anything
    operation: tuple[Callable, int]  # new = x <Callable> int
    divisor: int
    stress_divisor: int = attrs.field(kw_only=True, default=3)
    throw_dest: tuple[int, int]  # (trueMonkey, falseMonkey)a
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

        if self.stress_divisor == 3:
            item.value = item_op(item) // self.stress_divisor
        else:
            item.value = item_op(item) % self.stress_divisor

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
            # logger.debug(f'throw {item} to {dest}')
            self.monkeys[dest].catch_item(item)

    def run_cycle(self):
        for mnum in range(len(self.monkeys)):
            self.throw_one(mnum)


class Solution(StrSplitSolution):
    _year = 2022
    _day = 11

    separator = '\n\n'

    def make_barrel(self):
        return Barrel([Monkey.from_str(m) for m in self.input])

    @answer(66124)
    def part_1(self):
        barrel = self.make_barrel()

        for _ in range(20):
            barrel.run_cycle()

        throws = [m.thrown for m in barrel.monkeys]
        throws.sort(reverse=True)

        return throws[0] * throws[1]

    @answer(19309892877)
    def part_2(self):
        barrel = self.make_barrel()

        d = [m.divisor for m in barrel.monkeys]

        stress_d = reduce(operator.mul, d)

        for m in barrel.monkeys:
            m.stress_divisor = stress_d

        for _ in range(10000):
            barrel.run_cycle()

        throws = [m.thrown for m in barrel.monkeys]
        throws.sort(reverse=True)

        logger.debug(f'{throws=}')

        return throws[0] * throws[1]
