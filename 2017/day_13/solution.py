import attrs
from aoc_base import StrSplitSolution, answer


@attrs.define
class Scanner:
    max_depth: int

    def at_zero(self, tm):
        """alt way to see if depth == 0"""
        return tm % ((2 * self.max_depth) - 2) == 0


@attrs.define
class ScannerList:
    scannerlist: list[Scanner] = attrs.field(factory=list)

    @classmethod
    def from_list(cls, data):
        layers = []
        depths = []
        for line in data:
            layer, depth = line.split(':')
            layers.append(int(layer))
            depths.append(int(depth))

        slist = [None] * (max(layers) + 1)

        for layer, depth in zip(layers, depths, strict=True):
            slist[layer] = Scanner(depth)

        return cls(slist)

    @property
    def max_layer(self):
        return len(self.scannerlist)

    def score_run(self):
        score = 0

        for tm, scanner in enumerate(self.scannerlist):
            if scanner and scanner.at_zero(tm):
                score += scanner.max_depth * tm

        return score

    def clean_run(self, start_time):

        for tm, scanner in enumerate(self.scannerlist, start=start_time):
            if scanner and scanner.at_zero(tm):
                return False

        return True


class Solution(StrSplitSolution):
    _year = 2017
    _day = 13

    @answer((1624, 3923436))
    def solve(self):
        slist = ScannerList.from_list(self.input)

        part_1 = slist.score_run()

        part_2 = 0

        while True:
            if slist.clean_run(part_2):
                break
            part_2 += 1

        return (part_1, part_2)
