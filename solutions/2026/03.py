import numpy as np


def str_to_list(input_string: str) -> list[tuple[int, int]]:
    rows = input_string.strip().split('\n')
    grid = np.array([list(row) for row in rows])
    return [(int(row[0]), int(row[1])) for row in np.argwhere(grid == "#")]


def part_1(input_string: str) -> int:
    squares = 0
    indices = str_to_list(input_string)
    indices = sorted(indices, key=lambda x: x[0])
    for i in range(len(indices) - 1):
        for j in range(i + 1, len(indices)):
            if indices[i][0] != indices[j][0]:
                break
            else:
                l = indices[j][1] - indices[i][1]
                if (indices[i][0] + l, indices[i][1]) in indices and (indices[i][0] + l, indices[i][1] + l) in indices:
                    squares += 1
    return squares


def part_2(input_string: str) -> int:
    squares = []
    indices = str_to_list(input_string)
    indices = sorted(indices, key=lambda x: x[0])
    for x in range(len(indices) - 1):
        for y in range(x + 1, len(indices)):
            i1, j1 = indices[x]
            i2, j2 = indices[y]
            dx = j2 - j1
            dy = i2 - i1
            if (i1 + dx, j1 - dy) in indices and (i1 + dx + dy, j1 + dx - dy) in indices:
                coords = {(i1, j1), (i2, j2), (i1 + dx, j1 - dy), (i1 + dx + dy, j1 + dx - dy)}
                if coords not in squares:
                    squares.append(coords)
    return len(squares)


if __name__ == '__main__':
    with open('../../data/2026/03.txt', 'r') as f:
        string = f.read().strip()

    print(f'Part 1: {part_1(string)}')
    print(f'Part 2: {part_2(string)}')