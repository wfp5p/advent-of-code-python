from itertools import batched

from aoc_base import StrSplitSolution, answer


def isValid(x):
    astr = str(x)
    half, remain = divmod(len(astr), 2)
    if remain:  # odds are always valid
        return True

    return astr[half:] != astr[:half]


def isValid2(x):
    astr = str(x)
    half = len(astr) // 2
    for sz in range(1, half + 1):
        if len({''.join(b) for b in batched(astr, sz, strict=False)}) == 1:
            return False

    return True


def testRange(rng, *, validTest=isValid):
    r = rng.split('-')
    for x in range(int(r[0]), int(r[1]) + 1):
        if not validTest(x):
            yield x


class Solution(StrSplitSolution):
    _year = 2025
    _day = 2
    separator = ','

    @answer((18952700150, 28858486244))
    def solve(self):
        invalids = []
        for rng in self.input:
            invalids.extend(list(testRange(rng)))

        part_1 = sum(invalids)

        invalids = []
        for rng in self.input:
            invalids.extend(list(testRange(rng, validTest=isValid2)))

        part_2 = sum(invalids)

        return (part_1, part_2)
