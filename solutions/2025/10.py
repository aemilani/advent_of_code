import numpy as np
from itertools import combinations


def parse_input(input_string: str) -> tuple[list[str], list[list[tuple[int, ...]]], list[tuple[int, ...]]]:
    lines = input_string.split('\n')
    lights = [l.split(']')[0][1:].replace('.', '0').replace('#', '1') for l in lines]

    buttons_str = [l.split(']')[1].split('{')[0].strip()[1:-1].split(') (') for l in lines]
    buttons = []
    for b_str in buttons_str:
        b = []
        for item in b_str:
            b.append(tuple([int(i) for i in item.split(',')]))
        buttons.append(b)

    jolts_str = [l.split('{')[1][:-1] for l in lines]
    jolts = []
    for j_str in jolts_str:
        parts = j_str.split(',')
        j = [int(p) for p in parts]
        jolts.append(tuple(j))

    return lights, buttons, jolts


def part_1(input_string: str) -> int:
    lights_list, buttons_list, _ = parse_input(input_string)

    min_presses = []
    for lights, buttons in zip(lights_list, buttons_list):
        found = False
        n_lights = len(lights)
        lights_bin = int(lights, 2)

        buttons_bin = []
        for b_tup in buttons:
            b_bin = 0
            for b in b_tup:
                b_bin += 2 ** (n_lights - b - 1)
            buttons_bin.append(b_bin)

        for n_buttons in range(1, len(buttons)):
            combs = combinations(buttons_bin, n_buttons)
            for comb in combs:
                res = 0
                for press in comb:
                    res ^= press
                if res == lights_bin:
                    min_presses.append(n_buttons)
                    found = True
                    break
            if found:
                break

    return sum(min_presses)


def part_2(input_string: str) -> int:
    _, buttons_list, jolts_list = parse_input(input_string)

    min_presses = []
    for buttons, jolts in zip(buttons_list, jolts_list):
        found = False
        n_buttons = len(buttons)
        n_lights = len(jolts)

        button_matrix = np.zeros((n_buttons, n_lights))
        for i, button in enumerate(buttons):
            for b in button:
                button_matrix[i, b] = 1

        jolts_matrix = np.array(jolts).reshape((len(jolts), 1))


    return sum(min_presses)


if __name__ == '__main__':
    with open('../../data/2025/10.txt', 'r') as f:
        string = f.read().strip()
    string = ("[.##.] (3) (1,3) (2) (2,3) (0,2) (0,1) {3,5,4,7}\n"
              "[...#.] (0,2,3,4) (2,3) (0,4) (0,1,2) (1,2,3,4) {7,5,12,7,2}\n"
              "[.###.#] (0,1,2,3,4) (0,3,4) (0,1,2,4,5) (1,2) {10,11,11,5,10,5}")

    print(f'Part 1: {part_1(string)}')
    print(f'Part 2: {part_2(string)}')