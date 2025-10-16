import hashlib

from aoc_base import StrSplitSolution, answer


def getdigest(txt):
    return hashlib.md5(txt.encode()).hexdigest()


def getVals(txt):
    val = 1
    part1 = 0
    part2 = 0

    while True:
        astr = txt + str(val)
        amd5 = getdigest(astr)
        if not part1 and amd5[:5] == '00000':
            part1 = val
        if not part2 and amd5[:6] == '000000':
            part2 = val
        if part1 and part2:
            return part1, part2
        val += 1


class Solution(StrSplitSolution):
    _year = 2015
    _day = 4

    @answer((282749, 9962624))
    def solve(self) -> tuple[int, int]:
        part_1, part_2 = getVals(self.input[0])

        return (part_1, part_2)
