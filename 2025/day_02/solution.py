from aoc_base import StrSplitSolution, answer


def isValid(x):
    astr = str(x)
    half, remain = divmod(len(astr), 2)
    if remain:  # odds are always valid
        return True

    return astr[half:] != astr[:half]


def testRange(rng):
    r = rng.split('-')
    for x in range(int(r[0]), int(r[1]) + 1):
        if not isValid(x):
            yield x


class Solution(StrSplitSolution):
    _year = 2025
    _day = 2
    separator = ','

    @answer((18952700150, None))
    def solve(self):
        invalids = []
        for rng in self.input:
            invalids.extend(list(testRange(rng)))

        part_1 = sum(invalids)

        return (part_1, None)
