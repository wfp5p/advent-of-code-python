import re
from itertools import batched

import attrs
from aoc_base import StrSplitSolution, answer
from loguru import logger


@attrs.define
class MapRange:
    dst_start: int
    src_start: int
    length: int

    @classmethod
    def from_str(cls, astr):
        x = astr.split()
        return cls(int(x[0]), int(x[1]), int(x[2]))

    def xlate(self, src_num):
        if self.src_start <= src_num < self.src_start + self.length:
            return self.dst_start + src_num - self.src_start
        return None

    def xlate_R(self, dest_num):
        if self.dst_start <= dest_num < self.dst_start + self.length:
            return self.src_start + dest_num - self.dst_start
        return None


@attrs.define
class SeedMap:
    src: str
    dest: str
    ranges: list[MapRange] = attrs.field(factory=list)

    @classmethod
    def from_str(cls, astr):
        rows = astr.split('\n')
        m = re.search(r'^(\S+)-to-(\S+)\s', rows[0])
        if not m:
            raise ValueError

        return cls(m[1], m[2], [MapRange.from_str(row) for row in rows[1:]])

    def xlate(self, src_num):
        for r in self.ranges:
            d = r.xlate(src_num)
            if d is not None:
                return d
        return src_num

    def xlate_R(self, dest_num):
        for r in self.ranges:
            d = r.xlate_R(dest_num)
            if d is not None:
                return d
        return dest_num


@attrs.define
class P2Range:
    start: int
    sz: int

    def in_range(self, x):
        return self.start <= x < self.start + self.sz


@attrs.define
class P2Ranges:
    ranges: list[P2Range] = attrs.field(factory=list)

    def in_ranges(self, x):
        return any(r.in_range(x) for r in self.ranges)


def min_range(maps, rng):
    retval = float('inf')
    for r in rng:
        x = r
        for m in maps:
            x = m.xlate(x)
        retval = min(retval, x)
    return retval


class Solution(StrSplitSolution):
    _year = 2023
    _day = 5

    separator = '\n\n'

    def __aoc_post_init__(self):
        _, sstr = self.input[0].split(':')
        self.seeds = tuple(int(x) for x in sstr.split())

        self.seed_maps = [SeedMap.from_str(row) for row in self.input[1:]]

    def map_seed(self, seed_num):
        """map seed to location"""
        x = seed_num
        for m in self.seed_maps:
            x = m.xlate(x)
        return x

    def map_location(self, loc_num):
        """map location to seed"""
        x = loc_num
        for m in self.seed_maps[::-1]:
            x = m.xlate_R(x)
        return x

    @answer((282277027, 11554135))
    def solve(self):

        locations = [self.map_seed(seed) for seed in self.seeds]
        logger.debug(f'{locations}')

        part_1 = min(locations)

        p2ranges = P2Ranges([P2Range(x[0], x[1]) for x in batched(self.seeds, 2)])
        location = 0

        while True:
            seed = self.map_location(location)
            if p2ranges.in_ranges(seed):
                break
            location += 1

        part_2 = location

        return (part_1, part_2)
