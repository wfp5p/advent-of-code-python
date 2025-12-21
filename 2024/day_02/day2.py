#! /usr/bin/python

import argparse
from itertools import pairwise

from pylibwfp import file_arg_exist


def dprint(st):
    if args.debug:
        print(st)


def vprint(st):
    if args.verbose:
        print(st)


def isReverse(l):
    b = l[1]

    if b == l[0]:
        b = l[2]

    return l[0] > b


def testLine(l):
    decreasing = isReverse(l)

    def goodPair(a, b):
        diff = a - b
        dprint(f'{a=} {b=} {diff=} {decreasing}')
        if diff == 0:
            return False

        if not decreasing:
            diff = -diff

        if diff <= 0 or diff > 3:
            return False

        return True

    for a, b in pairwise(l):
        if not goodPair(a, b):
            return False

    return True


def main():
    """main"""
    argp = argparse.ArgumentParser(description='Advent Skeleton')
    argp.add_argument('-d', '--debug', help='debug', action='store_true')
    argp.add_argument('-v', '--verbose', help='verbose', action='store_true')
    argp.add_argument('infile', help='Input file', type=file_arg_exist())
    global args  # noqa: PLW0603
    args = argp.parse_args()

    safe = 0
    ln = 0
    with open(args.infile, encoding='utf-8') as f:
        for line in f:
            if args.verbose:
                print(f'{ln}: ', end='')

            if testLine([int(x) for x in line.split()]):
                safe += 1
                vprint('Safe')
            else:
                vprint('Unsafe')

    print(safe)


if __name__ == '__main__':
    main()
