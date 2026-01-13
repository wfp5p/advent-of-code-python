import itertools

import attrs
from aoc_base import StrSplitSolution, answer


@attrs.define(frozen=True)
class Point:
    x: int = attrs.field(converter=int)
    y: int = attrs.field(converter=int)

    def adj4(self):
        """return all surrounding points of given point"""
        for v in (-1, 1):
            yield from [Point(self.x + v, self.y), Point(self.x, self.y + v)]

    def nbors(self):
        for x, y in itertools.product((-1, 1), repeat=2):
            newx = self.x + x
            newy = self.y + y
            yield (Point(newx, self.y), Point(self.x, newy), Point(newx, newy))


@attrs.define
class RowGrid:
    grid: tuple[tuple] = attrs.field(converter=tuple)

    def inBounds(self, pt):
        if pt.x < 0 or pt.y < 0:
            return False

        try:
            _x = self.grid[pt.y][pt.x]
            return True
        except IndexError:
            return False

    def getLetter(self, pt):
        if not self.inBounds(pt):
            return None

        return self.grid[pt.y][pt.x]

    def iter_grid(self):
        for y, row in enumerate(self.grid):
            for x, _c in enumerate(row):
                yield Point(x, y)

    def matching4(self, pt):
        cur_letter = self.getLetter(pt)
        for p in pt.adj4():
            if self.getLetter(p) == cur_letter:
                yield p


class Solution(StrSplitSolution):
    _year = 2024
    _day = 12

    @answer((1431440, 869070))
    def solve(self):
        rowgrid = RowGrid([tuple(line.rstrip()) for line in self.input])
        visted = set()
        all_regions = []

        for pt in rowgrid.iter_grid():
            if pt in visted:
                continue

            cur_region = set()
            q = [pt]

            while q:
                cur_pt = q.pop()
                if cur_pt in cur_region:
                    continue

                cur_region.add(cur_pt)
                q.extend(rowgrid.matching4(cur_pt))

            all_regions.append(cur_region)
            visted |= cur_region

        part1 = 0
        part2 = 0
        for region in all_regions:
            fence_size = sum(4 - len(list(rowgrid.matching4(ptr))) for ptr in region)
            part1 += fence_size * len(region)

            corners = 0
            # part 2
            for pt in region:
                for lr, ud, diag in pt.nbors():
                    if lr not in region and ud not in region:
                        corners += 1

                    if lr in region and ud in region and diag not in region:
                        corners += 1

            part2 += corners * len(region)

        return (part1, part2)
