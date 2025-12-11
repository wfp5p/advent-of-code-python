import attrs
import graph_tool.all as gt
from aoc_base import StrSplitSolution, answer


@attrs.define
class Middle:
    start: int
    end: int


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
        if self.use_test_data:
            return None
        return len(list(gt.all_paths(self.graph, self.nodes['you'], self.nodes['out'])))

    @answer(296006754704850)
    def part_2(self):

        start_val = self.nodes['svr']
        fft_val = self.nodes['fft']
        dac_val = self.nodes['dac']
        end_val = self.nodes['out']

        # which way, only 1 will be available because there are no loops
        foo = gt.shortest_path(self.graph, fft_val, dac_val)
        if foo[0]:
            middle = Middle(fft_val, dac_val)
        else:
            middle = Middle(dac_val, fft_val)

        lastsize = sum(1 for _ in gt.all_paths(self.graph, middle.end, end_val))

        # reversing the graph makes this run at a reasonable speed
        RG = gt.GraphView(self.graph, reversed=True)
        startsize = sum(1 for _ in gt.all_paths(RG, middle.start, start_val))

        # stupid hack that makes the run time reasonable
        min_middle = gt.shortest_distance(self.graph, middle.start, middle.end) + 2
        last_middle = 0
        for cutoff in range(min_middle, min_middle + 5):
            middlesize = sum(
                1
                for _ in gt.all_paths(
                    self.graph, middle.start, middle.end, cutoff=cutoff
                )
            )

            if middlesize == last_middle:
                break
            last_middle = middlesize

        return startsize * middlesize * lastsize
