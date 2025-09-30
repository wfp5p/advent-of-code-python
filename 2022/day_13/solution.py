import ast
from enum import Enum

from aoc_base import StrSplitSolution, answer


class Order(Enum):
    LEFT = 1
    RIGHT = 2
    EQUAL = 3


def dequeue(alist):
    """more correctly this is a popleft"""
    try:
        return alist.pop(0)
    except IndexError:
        return None


def compare_int(lval, rval):
    compInt = lval - rval

    if compInt < 0:  # rval is bigger
        return Order.RIGHT
    if compInt > 0:
        return Order.LEFT
    return Order.EQUAL


def compare_pair(lval, rval):
    match lval, rval:
        case int(), int():
            return compare_int(lval, rval)
        case list(), int():
            return compare_pair(lval, [rval])
        case int(), list():
            return compare_pair([lval], rval)
        case list(), list():
            for l, r in zip(lval, rval, strict=False):  # noqa: E741
                if (result := compare_pair(l, r)) != Order.EQUAL:
                    return result
            return compare_int(len(lval), len(rval))


class Solution(StrSplitSolution):
    _year = 2022
    _day = 13

    separator = '\n\n'

    def build_lists(self):
        self.input_pairs = []
        for line in self.input:
            strs = line.split('\n')
            self.input_pairs.append((
                ast.literal_eval(strs[0]),
                ast.literal_eval(strs[1]),
            ))

    @answer((5185, 23751))
    def solve(self) -> tuple[int, int]:
        self.build_lists()

        part_1 = 0
        index_of_2 = 1
        index_of_6 = 2  # because we know [[2]] is above this

        for idx, pair in enumerate(self.input_pairs, start=1):
            if compare_pair(pair[0], pair[1]) == Order.RIGHT:
                part_1 += idx

            for pkt in pair:
                if compare_pair(pkt, [[2]]) == Order.RIGHT:
                    index_of_2 += 1
                if compare_pair(pkt, [[6]]) == Order.RIGHT:
                    index_of_6 += 1

        part_2 = index_of_2 * index_of_6

        return (part_1, part_2)
