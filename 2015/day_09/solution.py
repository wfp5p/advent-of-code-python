import itertools
import re

from aoc_base import StrSplitSolution, answer


class Solution(StrSplitSolution):
    _year = 2015
    _day = 9

    @answer((251, 898))
    def solve(self):

        routes = {}

        pattern = re.compile(r'^(?P<city1>\S+)\s+to\s+(?P<city2>\S+)\s+=\s+(?P<dist>\d+)')
        for line in self.input:
            if m := pattern.search(line):
                routes.setdefault(m['city1'], {})[m['city2']] = int(m['dist'])
                routes.setdefault(m['city2'], {})[m['city1']] = int(m['dist'])

        distances = [
            sum(routes[c1][c2] for c1, c2 in itertools.pairwise(route))
            for route in itertools.permutations(routes.keys())
        ]

        distances.sort()
        part1 = distances[0]
        part2 = distances[-1]

        return (part1, part2)
