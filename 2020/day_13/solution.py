from functools import reduce
from itertools import starmap
from operator import mul

import attrs
from aoc_base import StrSplitSolution, answer


@attrs.define
class WaitInfo:
    mins: int = 0
    bus_id: int = 0


@attrs.define
class BusInfo:
    offset: int
    bus_str: str

    @property
    def bus_id(self):
        try:
            return int(self.bus_str)
        except ValueError:
            return None


@attrs.define
class BusList:
    busses: list[BusInfo]

    @classmethod
    def from_str(cls, astr):
        return cls(list(starmap(BusInfo, enumerate(astr.split(',')))))

    def iter_no_xid(self):
        for bus in self.busses:
            if bus.bus_id is not None:
                yield bus


def chinese_remainder(n, a):
    """
    Chinese Remainder Theorem.

    :param n: list of integers
    :param a: remainders when <some int> is divided by n
    """
    s = 0
    product = reduce(mul, n)
    for n1, a1 in zip(n, a, strict=False):
        p = product // n1
        s += a1 * pow(p, -1, n1) * p
    return s % product


class Solution(StrSplitSolution):
    _year = 2020
    _day = 13

    def __aoc_post_init__(self):
        self.start_time = int(self.input[0])
        self.busses = BusList.from_str(self.input[1])

    def part1(self):
        min_wait = WaitInfo()

        for bus in self.busses.iter_no_xid():
            x = bus.bus_id
            div, mod = divmod(self.start_time, x)
            if mod != 0:
                div += 1

            w = x * div - self.start_time
            if min_wait.bus_id == 0 or w < min_wait.mins:
                min_wait.mins = w
                min_wait.bus_id = x

        return min_wait.mins * min_wait.bus_id

    @answer((296, 535296695251210))
    def solve(self) -> tuple[int, int]:
        part_1 = self.part1()

        # part 2
        n = []
        a = []
        for x in self.busses.iter_no_xid():
            n.append(x.bus_id)
            a.append(-x.offset % x.bus_id)

        part_2 = chinese_remainder(n, a)

        return (part_1, part_2)
