from functools import cache

from aoc_base import StrSplitSolution, answer


def num_paths2(nodes, start, end, required):
    @cache
    def count_paths(start, end, required):
        required -= {start}
        if start == end:
            if required:  # haven't visted all required nodes
                return 0
            return 1

        return sum(count_paths(nxt, end, required) for nxt in nodes[start])

    return count_paths(start, end, required)


class Solution(StrSplitSolution):
    _year = 2025
    _day = 11

    def __aoc_post_init__(self):
        nodes = {}
        nodes['out'] = ()

        for row in self.input:
            nodes[row[:3]] = tuple(row[5:].split())

        self.nodes = nodes

    def num_paths(self, start, end):
        if start == end:
            return 1
        return sum(self.num_paths(nxt, end) for nxt in self.nodes[start])

    @answer(494)
    def part_1(self):
        return self.num_paths('you', 'out')

    @answer(296006754704850)
    def part_2(self):
        return num_paths2(self.nodes, 'svr', 'out', frozenset(('fft', 'dac')))
