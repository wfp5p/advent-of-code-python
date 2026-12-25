import itertools
import math

from aoc_base import IntSplitSolution, answer


def get_candidates(alist, bucket_wt, bucket_size):
    for p in itertools.combinations(alist, bucket_size):
        if sum(p) == bucket_wt:
            yield p


def split_list(nums, buckets):
    assert len(nums) == len(set(nums))

    total_wt = sum(nums)
    bucket_wt = total_wt // buckets

    for x in range(1, 10):
        candidates = list(get_candidates(nums, bucket_wt, x))
        if candidates:
            break

    return candidates


class Solution(IntSplitSolution):
    _year = 2015
    _day = 24

    @answer(10439961859)
    def part_1(self):
        small_parts = split_list(self.input, 3)
        QEs = [math.prod(x) for x in small_parts]

        return min(QEs)

    @answer(72050269)
    def part_2(self):
        small_parts = split_list(self.input, 4)
        QEs = [math.prod(x) for x in small_parts]

        return min(QEs)
