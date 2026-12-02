def step(c1: str, c2: str) -> int:
    colors = "roygbv"
    i1 = colors.index(c1)
    i2 = colors.index(c2)
    if i1 == i2:
        return 6
    elif i2 < i1:
        return i2  + 6 - i1
    else:
        return i2 - i1


def calculate_distance(path: str) -> int:
    distance = 0
    for i in range(len(path) - 1):
        distance += step(path[i], path[i + 1])
    return distance


def part_1(input_string: str) -> int:
    path = "r" + input_string
    return calculate_distance(path)



def part_2(input_string: str) -> int:
    path = "r" + input_string
    color_map = {"r": 0, "v": 1, "b": 2, "g": 3, "y": 4, "o": 5}
    path_sorted = "".join(sorted(list(path), key=lambda x: color_map[x]))
    return calculate_distance(path_sorted)


if __name__ == '__main__':
    with open('../../data/2026/02.txt', 'r') as f:
        string = f.read().strip()

    print(f'Part 1: {part_1(string)}')
    print(f'Part 2: {part_2(string)}')