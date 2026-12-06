def part_1(input_string: str) -> int:
    codes = input_string.strip().split('\n')
    n = 0
    for code in codes:
        for l in range(len(set(list(code)) - {"?"}), len(code) + 1):
            if l == 0:
                n += 1
                break
            correct = 0
            for r in range(l):
                chars = [code[r + ind] for ind in range(0, len(code) - r, l)]
                if len(set(chars) - {"?"}) > 1:
                    break
                correct += 1
            if correct == l:
                n += l
                break
    return n


def part_2(input_string: str) -> int:
    code = input_string.strip().replace('\n', '')
    for l in range(len(set(list(code)) - {"?"}), len(code) + 1):
        if l == 0:
            return 1
        correct = 0
        for r in range(l):
            chars = [code[r + ind] for ind in range(0, len(code) - r, l)]
            if len(set(chars) - {"?"}) > 1:
                break
            correct += 1
        if correct == l:
            return l
    return len(code)


if __name__ == '__main__':
    with open('../../data/2026/04.txt', 'r') as f:
        string = f.read().strip()

    print(f'Part 1: {part_1(string)}')
    print(f'Part 2: {part_2(string)}')