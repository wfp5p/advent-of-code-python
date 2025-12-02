import concurrent.futures
import re
from functools import partial
from itertools import batched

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
        x = seed_num
        for m in self.seed_maps:
            x = m.xlate(x)
        return x

    @answer((282277027, 11554135))
    def solve(self):

        locations = [self.map_seed(seed) for seed in self.seeds]
        logger.debug(f'{locations}')

        part_1 = min(locations)

        p2ranges = [range(x[0], x[0] + x[1]) for x in batched(self.seeds, 2)]

        p2min = partial(min_range, self.seed_maps)

        with concurrent.futures.ProcessPoolExecutor(max_workers=30) as executor:
            part_2 = min(x for x in executor.map(p2min, p2ranges))

        return (part_1, part_2)
