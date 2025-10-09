import math
import operator
from itertools import batched

from aoc_base import StrSplitSolution, answer
from loguru import logger

OPS = (
    sum,
    math.prod,
    min,
    max,
    operator.itemgetter(0),
    lambda x: int(x[0] > x[1]),
    lambda x: int(x[0] < x[1]),
    lambda x: int(x[0] == x[1]),
)


def binstr_to_int(bstr):
    if isinstance(bstr, str):
        return int(bstr, 2)
    return bstr


def pkt(data, idx=0):
    pver = binstr_to_int(data[idx : idx + 3])
    ptype = binstr_to_int(data[idx + 3 : idx + 6])
    idx += 6

    if ptype == 4:
        binstr = ''
        sentinel = True
        while sentinel:
            sentinel = data[idx] == '1'
            binstr += data[idx + 1 : idx + 5]
            idx += 5
        return idx, pver, binstr_to_int(binstr)

    values = []
    Ibit = data[idx]
    logger.debug(f'{Ibit=}')
    idx += 1

    if Ibit == '0':
        totalbits = binstr_to_int(data[idx : idx + 15])
        idx += 15

        logger.debug(f'read {totalbits} bits')
        stop_at = idx + totalbits

        while idx < stop_at:
            idx, version, val = pkt(data, idx)
            pver += version
            values.append(val)
    else:
        num_pkts = binstr_to_int(data[idx : idx + 11])
        idx += 11

        logger.debug(f'read {num_pkts} subs')

        for _ in range(num_pkts):
            idx, version, val = pkt(data, idx)
            pver += version
            values.append(val)

    logger.debug(f'{values=}')

    return idx, pver, OPS[ptype](values)


class Solution(StrSplitSolution):
    _year = 2021
    _day = 16

    def __aoc_post_init__(self):
        self.packets = []
        for line in self.input:
            binstr = ''
            for b in batched(line, 8):
                hstr = ''.join(b)
                pad = len(hstr) * 4
                binstr += f'{int(hstr, 16):0{pad}b}'
            self.packets.append(binstr)

    @answer((852, 19348959966392))
    def solve(self) -> tuple[int, int]:
        if self.use_test_data:
            part_1 = 0
            part_2 = 0
            for bstr in self.packets:
                _, total, value = pkt(bstr)
                print(f'{total=} {value=}')
        else:
            _, part_1, part_2 = pkt(self.packets[0])

        return (part_1, part_2)
