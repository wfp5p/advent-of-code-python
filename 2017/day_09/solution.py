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


score2 = 0


def repl_score(m):
    global score2  # noqa: PLW0603
    score2 += len(m.group(0)) - 2
    return ''


class Solution(TextSolution):
    _year = 2017
    _day = 9

    @answer((12396, 6346))
    def solve(self) -> tuple[int, int]:
        self.debug(f'{self.input=}')

        canceled_str = re.sub(r'!.', '', self.input)
        self.debug(f'{canceled_str=}')

        no_garbage = re.sub(r'<[^>]*>', repl_score, canceled_str)
        self.debug(f'{no_garbage=}')

        part_1 = score1(no_garbage)
        part_2 = score2

        return (part_1, part_2)
