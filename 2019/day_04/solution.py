import itertools
import re

from aoc_base import TextSolution, answer


def isValid1(pw):
    hasDouble = False
    for p in itertools.pairwise(str(pw)):
        if p[0] == p[1]:
            hasDouble = True
        if p[1] < p[0]:
            return False

    return hasDouble


def isValid2(pw):
    pwstr = str(pw)
    for p in itertools.pairwise(pwstr):
        if p[1] < p[0]:
            return False

    # now we need to test for doubles without triples+
    newStr = re.sub(r'(\d)\1{2,}', '', pwstr)  # remove 3+
    if re.search(r'(\d)\1', newStr):
        return True
    return False


class Solution(TextSolution):
    _year = 2019
    _day = 4

    @answer((460, 290))
    def solve(self) -> tuple[int, int]:
        h = self.input.split('-')
        low = int(h[0])
        high = int(h[1])

        part_1 = 0
        part_2 = 0
        for pw in range(low, high + 1):
            if isValid1(pw):
                part_1 += 1
            if isValid2(pw):
                part_2 += 1

        return (part_1, part_2)
