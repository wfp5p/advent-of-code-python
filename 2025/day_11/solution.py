import networkx as nx

from aoc_base import StrSplitSolution, answer


class Solution(StrSplitSolution):
    _year = 2025
    _day = 11

    def __aoc_post_init__(self):
        g = {}

        for row in self.input:  # all nodes are 3 letters
            g[row[:3]] = list(row[5:].split())

        self.graph = nx.from_dict_of_lists(g, create_using=nx.DiGraph)

    @answer(494)
    def part_1(self):
        return len(list(nx.all_simple_paths(self.graph, 'you', 'out')))

    def part_2(self):
        pass
