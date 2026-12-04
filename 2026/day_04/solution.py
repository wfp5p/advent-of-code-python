from aoc_base import StrSplitSolution, answer


def minRun(astr):
    def minsize(x):
        return len(set(x) - {'?'})

    if (msize := minsize(astr)) <= 1:
        return 1

    # we don't need to sub ?, we can just make sure every xth letter is equal or a ?
    while msize < len(astr):
        lettersets = [astr[x::msize] for x in range(msize)]
        if any(minsize(x) > 1 for x in lettersets):
            msize += 1
            continue
        return msize
    return msize


class Solution(StrSplitSolution):
    _year = 2026
    _day = 4

    @answer(8112)
    def part_1(self):
        totals = [minRun(line) for line in self.input]
        return sum(totals)

    @answer(1668)
    def part_2(self):
        longline = ''.join(self.input)
        return minRun(longline)
