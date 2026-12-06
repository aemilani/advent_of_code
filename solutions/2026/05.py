from itertools import product
from collections import deque


def str_to_buttons(input_string: str) -> list[str]:
    return input_string.replace("[", "").replace("]", "").split(' ')


def act(screen: str, button: str) -> str:
    if button[0] == "*":
        return str(int(screen) * int(button[1:]))
    elif button[0] == "/":
        return str(int(screen) // int(button[1:]))
    elif button == "oct":
        return oct(int(screen))[2:]
    elif button == "bksp":
        if len(screen) == 1:
            return "0"
        else:
            return screen[:-1]
    elif button.isnumeric():
        if screen == "0":
            return button
        else:
            return screen + button
    elif "->" in button:
        a, b = button.split("->")
        return screen.replace(a, b)
    else:
        return screen


def part_1(input_string: str) -> int:
    buttons = str_to_buttons(input_string)
    numbers = set()
    for i in range(1, 4):
        combs = product(buttons, repeat=i)
        for comb in combs:
            screen = '0'
            for button in comb:
                screen = act(screen, button)
            numbers.add(int(screen))
    return sum(numbers)


def part_2(input_string: str) -> int:
    buttons = str_to_buttons(input_string)
    stack = deque()
    numbers = {0}
    for button in buttons:
        stack.append([button])
    while stack:
        comb = stack.popleft()
        screen = "0"
        for button in comb:
            res = act(screen, button)
            if len(res) <= 4:
                screen = res
        if int(screen) not in numbers:
            numbers.add(int(screen))
            for button in buttons:
                stack.append(comb + [button])
    return sum(numbers)


if __name__ == '__main__':
    with open('../../data/2026/05.txt', 'r') as f:
        string = f.read().strip()

    print(f'Part 1: {part_1(string)}')
    print(f'Part 2: {part_2(string)}')