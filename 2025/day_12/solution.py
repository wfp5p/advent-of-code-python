import re

import attrs
from aoc_base import StrSplitSolution, answer


@attrs.frozen
class Region:
    width: int = attrs.field(converter=int)
    height: int = attrs.field(converter=int)
    box_counts: tuple = attrs.field(converter=tuple)

    @property
    def area(self):
        return self.width * self.height

    def can_fit_boxes(self):
        """true of all 3x3 boxes can fit"""
        total_needed = sum(self.box_counts)
        max_avail = (self.width // 3) * (self.height // 3)

        return max_avail >= total_needed


class Solution(StrSplitSolution):
    _year = 2025
    _day = 12

    def __aoc_post_init__(self):
        boxes = []  # number of # in each box
        regions = []

        box_hash = 0

        for row in self.input:
            if m := re.search(r'^(?P<width>\d+)x(?P<height>\d+): (?P<boxstr>.*)$', row):
                counts = [int(x) for x in m['boxstr'].split()]
                regions.append(Region(m['width'], m['height'], counts))
                continue

            if not row:
                boxes.append(box_hash)
                box_hash = 0
                continue

            box_hash += row.count('#')

        self.regions = regions
        self.boxes = boxes

    @answer(463)
    def part_1(self):
        total_good = 0
        total_maybe = 0

        for r in self.regions:
            if r.can_fit_boxes():
                total_good += 1
                continue

            hashs_needed = 0

            for x, y in zip(self.boxes, r.box_counts, strict=True):
                hashs_needed += x * y

            if hashs_needed <= r.area:
                total_maybe += 1

        # if this isn't 0, this problem requires an algorithm I'm not fooling with
        assert total_maybe == 0

        return total_good

    def part_2(self):
        pass
