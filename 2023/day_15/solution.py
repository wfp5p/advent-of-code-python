import attrs
from aoc_base import StrSplitSolution, answer


@attrs.define
class Lens:
    label: str
    value: int = attrs.field(converter=int)

    @classmethod
    def from_str(cls, astr):
        if astr[-1] == '-':
            return cls(astr[:-1], 0)
        x = astr.split('=')
        return cls(x[0], x[1])

    @property
    def hash(self):
        return my_hash(self.label)


@attrs.define
class LensBox:
    lbox: list[Lens] = attrs.field(factory=list)

    def find_idx(self, lens):
        for idx, item in enumerate(self.lbox):
            if item.label == lens.label:
                return idx
        return -1

    def op(self, lens):
        idx = self.find_idx(lens)
        if lens.value != 0:
            if idx == -1:
                self.lbox.append(lens)
            else:
                self.lbox[idx] = lens
        elif idx != -1:
            del self.lbox[idx]

    def score(self, boxnum):
        total = 0
        for slotnum, lens in enumerate(self.lbox, start=1):
            total += boxnum * slotnum * lens.value
        return total


class BigBox:
    def __init__(self):
        self.box = [LensBox() for _ in range(256)]

    def op(self, lens):
        self.box[lens.hash].op(lens)

    def score(self):
        total = 0
        for boxNum, b in enumerate(self.box, start=1):
            total += b.score(boxNum)
        return total


def my_hash(astr):
    v = 0
    for c in astr:
        v += ord(c)
        v *= 17
        v %= 256

    return v


class Solution(StrSplitSolution):
    _year = 2023
    _day = 15

    separator = ','

    @answer((514394, 236358))
    def solve(self) -> tuple[int, int]:
        part_1 = 0
        boxes = BigBox()

        for item in self.input:
            part_1 += my_hash(item)

            boxes.op(Lens.from_str(item))

        return (part_1, boxes.score())
