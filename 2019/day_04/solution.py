from aoc_base import TextSolution, answer
import itertools

def isValid1(pw):
    hasDouble = False
    for p in itertools.pairwise(str(pw)):
        if p[0] == p[1]:
            hasDouble = True
        if p[1] < p[0]:
            return False

    return hasDouble

class Solution(TextSolution):
    _year = 2019
    _day = 4


    @answer((460, None))
    def solve(self) -> tuple[int, int]:

        h = self.input.split('-')
        low = int(h[0])
        high = int(h[1])

        part_1 = 0
        for pw in range(low, high + 1):
            if isValid1(pw):
                part_1 += 1

        return (part_1, None)
