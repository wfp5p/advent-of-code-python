import itertools

from aoc_base import StrSplitSolution, answer


def replaceQs(alist):
    uset = set(alist) - {'?'}

    if len(uset) == 0:  # all ?s
        yield ['r']
    else:
        seenSet = set()
        for combo in itertools.combinations_with_replacement(uset, alist.count('?')):
            for x in itertools.permutations(combo):
                if x in seenSet:
                    continue
                seenSet.add(x)
                foo = []
                idx = 0
                for c in alist:
                    if c == '?':
                        foo.append(x[idx])
                        idx += 1
                    else:
                        foo.append(c)
                yield foo


def minRun(astr):
    def minLoop(astr, minsize=None):
        if minsize is None:
            minsize = len(set(astr))
        frag = tuple(astr[:minsize])
        for x in itertools.batched(astr[minsize:], minsize):
            if len(frag) == len(x):
                ftmp = frag
            else:
                ftmp = frag[: len(x)]

            if x != ftmp:
                return minLoop(astr, minsize + 1)

        return minsize

    return minLoop(astr)


class Solution(StrSplitSolution):
    _year = 2026
    _day = 4

    @answer(8112)
    def part_1(self):
        totals = [min(minRun(x) for x in replaceQs(line)) for line in self.input]
        return sum(totals)

    @answer(None)
    def part_2(self):
        pass
