from functools import cache

from aoc_base import StrSplitSolution, answer


@cache
def count_good(astr, scores):
    if not scores:
        if '#' not in astr:
            return 1
        return 0

    if not astr:
        return 0

    retval = 0

    if astr[0] in '.?':
        retval += count_good(astr[1:], scores)

    if astr[0] in '#?':
        score0 = scores[0]
        # wow this is ugly
        if (
            score0 <= len(astr)
            and astr[:score0].count('.') == 0
            and (score0 == len(astr) or astr[score0] != '#')
        ):
            retval += count_good(astr[score0 + 1 :], scores[1:])

    return retval


class Solution(StrSplitSolution):
    _year = 2023
    _day = 12

    def __aoc_post_init__(self):
        """process input to rows of (template, (scores))"""
        self.items = []
        for row in self.input:
            template, score_str = row.split()
            self.items.append((template, tuple(int(x) for x in score_str.split(','))))

    @answer((7407, 30568243604962))
    def solve(self) -> tuple[int, int]:
        part_1 = 0
        part_2 = 0

        for x in self.items:
            part_1 += count_good(x[0], x[1])
            part_2 += count_good('?'.join([x[0]] * 5), x[1] * 5)

        return (part_1, part_2)
