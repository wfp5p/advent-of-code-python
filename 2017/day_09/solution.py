import re

from aoc_base import TextSolution, answer


def score1(astring):
    total = 0
    depth = 0
    for c in astring:
        if c == '{':
            depth += 1
            total += depth

        if c == '}':
            depth -= 1

    return total


class Solution(TextSolution):
    _year = 2017
    _day = 9

    @answer((12396, None))
    def solve(self) -> tuple[int, int]:
        self.debug(f'{self.input=}')

        canceled_str = re.sub(r'!.', '', self.input)
        self.debug(f'{canceled_str=}')

        no_garbage = re.sub(r'<[^>]*>', '', canceled_str)
        self.debug(f'{no_garbage=}')

        part_1 = score1(no_garbage)

        return (part_1, None)
