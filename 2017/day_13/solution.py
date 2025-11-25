import attrs

from aoc_base import StrSplitSolution, answer


@attrs.define
class Scanner:
    max_depth: int
    depth: int = 0
    direction: int = 1

    def tick(self):
        if self.depth == self.max_depth - 1:
            self.direction = -1

        if self.depth == 0:
            self.direction = 1

        self.depth += self.direction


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

    def hit_value(self, layer):
        """return max_depth * layer if depth == 0"""
        if not self.scannerlist[layer] or self.scannerlist[layer].depth != 0:
            return 0

        return self.scannerlist[layer].max_depth * layer

    def tick_all(self):
        for scanner in self.scannerlist:
            if scanner:
                scanner.tick()


class Solution(StrSplitSolution):
    _year = 2017
    _day = 13

    @answer((1624, None))
    def solve(self):
        slist = ScannerList.from_list(self.input)

        part_1 = 0
        layer = 0

        while layer < slist.max_layer:
            part_1 += slist.hit_value(layer)
            slist.tick_all()
            layer += 1

        return (part_1, None)
