import re
from collections import Counter
from functools import cmp_to_key

from aoc_base import StrSplitSolution, answer

ROOM_RE = re.compile(r'^(.*)-(\d+)\[(\w+)')


def valid_room(roomStr):
    def sortCounts(a, b):
        if a[1] == b[1]:
            if a[0] < b[0]:
                return -1
            if b[0] > b[0]:
                return 1
            return 0
        if a[1] < b[1]:
            return 1
        return -1

    m = ROOM_RE.search(roomStr)
    (name, room_id, csum) = m.groups()

    charCount = Counter(name)
    del charCount['-']
    top5str = ''.join(
        x[0] for x in sorted(charCount.most_common(), key=cmp_to_key(sortCounts))
    )

    if csum == top5str[:5]:
        return int(room_id)
    return 0


class Solution(StrSplitSolution):
    _year = 2016
    _day = 4

    @answer((137896, None))
    def solve(self) -> tuple[int, int]:
        part_1 = sum(valid_room(room) for room in self.input)

        return (part_1, None)
