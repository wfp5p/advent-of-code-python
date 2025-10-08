from itertools import batched

from loguru import logger

from aoc_base import StrSplitSolution, answer


def binstr_to_int(bstr):
    if isinstance(bstr, str):
        return int(bstr, 2)
    return bstr


def pkt(data, idx=0):
    pver = binstr_to_int(data[idx : idx + 3])
    ptype = binstr_to_int(data[idx + 3 : idx + 6])
    idx += 6

    logger.debug(f'{pver} {ptype}')

    if ptype == 4:
        binstr = ''
        sentinel = True
        while sentinel:
            sentinel = data[idx] == '1'
            binstr += data[idx + 1 : idx + 5]
            idx += 5
        logger.debug(
            f'type 4 value: {binstr_to_int(binstr)}'
        )  # do something with value?
        return idx, pver

    Ibit = data[idx]
    logger.debug(f'{Ibit=}')
    idx += 1

    if Ibit == '0':
        totalbits = binstr_to_int(data[idx : idx + 15])
        idx += 15

        logger.debug(f'read {totalbits} bits')
        stop_at = idx + totalbits

        while idx < stop_at:
            idx, version = pkt(data, idx)
            pver += version
    else:
        num_pkts = binstr_to_int(data[idx : idx + 11])
        idx += 11

        logger.debug(f'read {num_pkts} subs')

        for _ in range(num_pkts):
            idx, version = pkt(data, idx)
            pver += version

    return idx, pver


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

    @answer((852, None))
    def solve(self) -> tuple[int, int]:
        if self.use_test_data:
            part_1 = 0
            for bstr in self.packets:
                _, total = pkt(bstr)
                print(f'{total=}')
        else:
            _, part_1 = pkt(self.packets[0])

        return (part_1, None)
