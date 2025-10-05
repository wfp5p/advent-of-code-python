import re
from collections import Counter
from itertools import compress

from aoc_base import StrSplitSolution, answer

ROOM_RE = re.compile(r'^(.*)-(\d+)\[(\w+)')


def valid_room(roomStr):
    m = ROOM_RE.search(roomStr)
    (name, room_id, csum) = m.groups()

    charCount = Counter(name)
    del charCount['-']
    top5str = ''.join(
        x[0] for x in sorted(charCount.most_common(), key=lambda x: (-x[1], x[0]))
    )

    if csum == top5str[:5]:
        return int(room_id)
    return 0


def rotate_word(word, value):
    def rotate_char(char, value):
        offset = value % 26
        retval = ord(char) + offset
        if retval > ord('z'):
            retval -= 26
        return chr(retval)

    retval = ''
    for c in word:
        retval += rotate_char(c, value)
    return retval


def decrypt(roomStr):
    m = ROOM_RE.search(roomStr)
    (name, room_id, _csum) = m.groups()

    words = [rotate_word(word, int(room_id)) for word in name.split('-')]

    if words == ['northpole', 'object', 'storage']:
        return room_id

    return 0


class Solution(StrSplitSolution):
    _year = 2016
    _day = 4

    @answer((137896, 501))
    def solve(self) -> tuple[int, int]:
        scores = [valid_room(room) for room in self.input]
        part_1 = sum(scores)

        for room in compress(self.input, scores):
            if part_2 := decrypt(room):
                break

        return (part_1, int(part_2))
