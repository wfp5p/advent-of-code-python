import graph_tool.all as gt

from aoc_base import StrSplitSolution, answer


class Solution(StrSplitSolution):
    _year = 2025
    _day = 11

    def __aoc_post_init__(self):
        self.nodes = {}
        self.graph = gt.Graph()

        self.nodes['out'] = self.graph.add_vertex()

        for row in self.input:
            self.nodes[row[:3]] = self.graph.add_vertex()

        for row in self.input:
            nn = row[:3]
            for v in list(row[5:].split()):
                self.graph.add_edge(self.nodes[nn], self.nodes[v])

    @answer(494)
    def part_1(self):
        return len(list(gt.all_paths(self.graph, self.nodes['you'], self.nodes['out'])))

    def part_2(self):
        pass
