#! /usr/bin/python

import argparse
import re
from pathlib import Path

from pylibwfp import file_arg_exist

RS = re.compile(r'mul\((\d{1,3}),(\d{1,3})\)', re.DOTALL)


def filterStuff(line):
    NOP = re.compile(r'don\'t\(\).*?do\(\)', re.DOTALL)

    return re.sub(NOP, '#', line)


def sumLine(line):
    total = 0
    for x in re.finditer(RS, line):
        if args.verbose:
            print(x)
        total += int(x.group(1)) * int(x.group(2))

    return total


def main():
    """main"""
    argp = argparse.ArgumentParser(description='Advent Skeleton')
    argp.add_argument('-d', '--debug', help='debug', action='store_true')
    argp.add_argument('-v', '--verbose', help='verbose', action='store_true')
    argp.add_argument('infile', help='Input file', type=file_arg_exist())
    global args  # noqa: PLW0603
    args = argp.parse_args()

    rawstr = Path(args.infile).read_text(encoding='utf-8')

    bigstr = filterStuff(rawstr)
    if args.debug:
        print(rawstr)
        print('---')
        print(bigstr)

    print(f'sum: {sumLine(bigstr)}')


if __name__ == '__main__':
    main()
