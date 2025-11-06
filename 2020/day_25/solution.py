import attrs
from aoc_base import IntSplitSolution, answer


def keyCalc(sn, curVal, loops):
    val = curVal
    for _ in range(loops):
        val *= sn
        val %= 20201227

    return val


@attrs.define
class KeyInfo:
    pKey: int
    loop_size: int = attrs.field(init=False)

    def __attrs_post_init__(self):
        val = 1
        loops = 1

        while True:
            val = keyCalc(7, val, 1)
            if val == self.pKey:
                self.loop_size = loops
                return
            loops += 1


class Solution(IntSplitSolution):
    _year = 2020
    _day = 25

    @answer((354320, None))
    def solve(self) -> tuple[int, int]:
        card_key = KeyInfo(self.input[0])
        door_key = KeyInfo(self.input[1])

        part_1 = keyCalc(card_key.pKey, 1, door_key.loop_size)
        assert part_1 == keyCalc(door_key.pKey, 1, card_key.loop_size)

        return (part_1, None)
