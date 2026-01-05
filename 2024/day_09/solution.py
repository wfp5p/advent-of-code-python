import itertools
from collections import OrderedDict
from operator import itemgetter

import attrs
from aoc_base import TextSolution, answer


@attrs.define
class File:
    id: int
    start: int
    size: int


@attrs.define
class FileMap:
    filemap: OrderedDict = attrs.field(factory=OrderedDict)

    @classmethod
    def from_diskmap(cls, diskmap):
        fm = OrderedDict()
        for k, g in itertools.groupby(enumerate(diskmap), key=itemgetter(1)):
            # k = group id
            grp = list(g)

            if k == -1:
                continue

            fm[k] = File(id=k, start=grp[0][0], size=len(grp))

        return cls(fm)


@attrs.define
class DiskMap1:
    diskmap: list[str]

    @classmethod
    def from_str(cls, mapstr):
        diskmap = []
        file_id = 0

        for p in itertools.batched(mapstr, n=2, strict=False):
            diskmap.extend(itertools.repeat(file_id, int(p[0])))
            file_id += 1
            if len(p) != 2:
                continue
            diskmap.extend(itertools.repeat(-1, int(p[1])))

        return cls(diskmap)

    def checksum(self):
        total = 0
        for idx, item in enumerate(self.diskmap):
            if item == -1:
                continue
            total += int(item) * idx
        return total

    def lastNoDot(self):
        """return index of last item != -1"""
        D = self.diskmap
        for idx in range(len(D) - 1, -1, -1):
            if D[idx] != -1:
                return idx
        return None

    def defrag(self):
        """find first dot, last nondot, swap until all dots at end"""
        while True:
            dp = self.diskmap.index(-1)
            nd = self.lastNoDot()
            if dp > nd:
                break
            self.diskmap[dp], self.diskmap[nd] = self.diskmap[nd], self.diskmap[dp]


@attrs.define
class DiskMap2(DiskMap1):
    filemap: FileMap = attrs.field(init=False)

    def __attrs_post_init__(self):
        self.filemap = FileMap.from_diskmap(self.diskmap)

    def defrag(self):
        def emptyRange(lastPoint, size):
            count = 0
            for idx in range(lastPoint):
                if self.diskmap[idx] != -1:
                    count = 0
                    continue

                count += 1
                if count >= size:
                    return idx - (count - 1)

            return None

        def swap(start, frm, count):
            a = slice(start, start + count)
            b = slice(frm, frm + count)
            self.diskmap[a], self.diskmap[b] = self.diskmap[b], self.diskmap[a]

        for v in reversed(self.filemap.filemap.values()):
            if (start := emptyRange(v.start, v.size)) is None:
                continue
            swap(start, v.start, v.size)


class Solution(TextSolution):
    _year = 2024
    _day = 9

    @answer(6200294120911)
    def part_1(self):
        DM = DiskMap1.from_str(self.input)
        DM.defrag()

        return DM.checksum()

    @answer(6227018762750)
    def part_2(self):
        DM = DiskMap2.from_str(self.input)
        DM.defrag()

        return DM.checksum()
