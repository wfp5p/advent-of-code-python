import re

import attrs
from loguru import logger

from aoc_base import StrSplitSolution, answer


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
        if src_num in range(self.src_start, self.src_start + self.length):
            return self.dst_start + src_num - self.src_start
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


class Solution(StrSplitSolution):
    _year = 2023
    _day = 5

    separator = '\n\n'

    def __aoc_post_init__(self):
        _, sstr = self.input[0].split(':')
        self.seeds = tuple(int(x) for x in sstr.split())

        self.seed_maps = [SeedMap.from_str(row) for row in self.input[1:]]

    def map_seed(self, seed_num):
        x = seed_num
        for m in self.seed_maps:
            x = m.xlate(x)
        return x

    @answer((282277027, None))
    def solve(self):

        locations = [self.map_seed(seed) for seed in self.seeds]
        logger.debug(f'{locations}')

        part_1 = min(locations)

        return (part_1, None)
