from itertools import pairwise

import attrs

from aoc_base import StrSplitSolution, answer


@attrs.define
class SomeString:
    astr: str

    def valid(self):
        def isVowel(char):
            return char in 'aeiou'

        def badPair(pair):
            return pair in {('a', 'b'), ('c', 'd'), ('p', 'q'), ('x', 'y')}

        vowels = 0
        doubles = 0

        for p in pairwise(self.astr):
            if badPair(p):
                return False

            if isVowel(p[0]):
                vowels += 1

            if p[0] == p[1]:
                doubles += 1

        if isVowel(self.astr[-1]):
            vowels += 1

        return vowels >= 3 and doubles >= 1


class Solution(StrSplitSolution):
    _year = 2015
    _day = 5

    @answer((236, None))
    def solve(self) -> tuple[int, int]:
        part_1 = 0
        for line in self.input:
            if SomeString(line).valid():
                part_1 += 1
        return (part_1, None)
