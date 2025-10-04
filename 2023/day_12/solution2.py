import re
from functools import cache

from aoc_base import StrSplitSolution, answer


@cache
def count_good(astr, scores):
    if not scores:
        return int(astr.count('#') == 0)

    if not astr:
        return 0

    retval = 0
    score = scores[0]

    match astr[0]:
        case '#':
            if re.match(
                rf'[\#\?]{ {score} }', astr
            ):  # astr starts with score of # or ?
                if len(scores) > 1:
                    if not ((len(astr) < score + 1) or astr[score] == '#'):
                        retval += count_good(astr[score + 1 :], scores[1:])
                    else:
                        return 0
                else:
                    retval += count_good(astr[score:], scores[1:])

        case '.':
            retval += count_good(astr[1:], scores)

        case '?':
            retval += count_good(astr.replace('?', '#', 1), scores) + count_good(
                astr.replace('?', '.', 1), scores
            )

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
