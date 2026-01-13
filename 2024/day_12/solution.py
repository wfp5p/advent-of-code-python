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

    @answer((1431440, None))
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
        for r in all_regions:
            fence_size = sum(4 - len(list(rowgrid.matching4(ptr))) for ptr in r)
            part1 += fence_size * len(r)

        return (part1, None)
