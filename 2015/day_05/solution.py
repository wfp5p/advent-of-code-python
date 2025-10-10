import re

import attrs
from aoc_base import StrSplitSolution, answer


@attrs.define
class SomeString:
    astr: str

    def valid1(self):
        def badPair(pair):
            return pair in {('a', 'b'), ('c', 'd'), ('p', 'q'), ('x', 'y')}

        if re.search(r'(ab|cd|pq|xy)', self.astr):
            return False

        if sum(1 if x in 'aeiou' else 0 for x in self.astr) < 3:
            return False

        return re.search(r'(\w)\1', self.astr) is not None

    def valid2(self):
        pairs = len(re.findall(r'(\w{2}).*\1', self.astr))
        triples = len(re.findall(r'(\w).\1', self.astr))

        return pairs and triples


class Solution(StrSplitSolution):
    _year = 2015
    _day = 5

    @answer((236, 51))
    def solve(self) -> tuple[int, int]:
        part_1 = 0
        part_2 = 0

        for line in self.input:
            ss = SomeString(line)
            if ss.valid1():
                part_1 += 1
            if ss.valid2():
                part_2 += 1
        return (part_1, part_2)
