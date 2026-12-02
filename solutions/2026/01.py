import math
from collections import Counter


def str_to_list(input_string: str) -> list[str]:
    return input_string.split('\n')


def part_1(input_string: str) -> int:
    l = str_to_list(input_string)
    counts = Counter(l)
    sorted_tuples = sorted(counts.items(), key=lambda x: x[1], reverse=True)
    return math.prod([int(item[0]) for item in sorted_tuples[:3]])


def part_2(input_string: str) -> int:
    l = str_to_list(input_string)
    counts = Counter(l)
    sorted_tuples = sorted(counts.items(), key=lambda x: x[1], reverse=False)
    return math.prod([int(item[0]) for item in sorted_tuples[:3]])


if __name__ == '__main__':
    with open('../../data/2026/01.txt', 'r') as f:
        string = f.read().strip()

    print(f'Part 1: {part_1(string)}')
    print(f'Part 2: {part_2(string)}')