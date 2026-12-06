from collections import deque


def get_graph(input_string: str) -> dict:
    return {ins.split('-')[0]: set(ins.split('-')[1].split(',')) for ins in input_string.split('\n')}


def get_nodes(input_string: str) -> set:
    dic = get_graph(input_string)
    s = set()
    for k, v in dic.items():
        s.add(k)
        for i in v:
            s.add(i)
    return s


def get_complete_graph(input_string: str) -> dict[str, set[str]]:
    graph = get_graph(input_string)
    nodes = get_nodes(input_string)

    graph_complete = {k: set() for k in nodes}
    for k, v in graph.items():
        graph_complete[k] = graph_complete[k] | v
        for i in v:
            graph_complete[i].add(k)
    return graph_complete


def part_1(input_string: str) -> str:
    graph = get_complete_graph(input_string)

    while len(graph) > 1:
        edge_nodes = [k for k, v in graph.items() if len(v) in [2, 3]]
        for e in edge_nodes:
            del graph[e]
            for k, v in graph.items():
                v.discard(e)

    return next(iter(graph))


def build_local_coords(graph: dict[str, set[str]]) -> dict[str, tuple[int, int]]:
    corner = next(node for node, nbs in graph.items() if len(nbs) == 2)
    n1, n2 = list(graph[corner])

    top_row = [corner, n1]
    while len(graph[top_row[-1]]) != 2:
        prev, curr = top_row[-2], top_row[-1]
        nxt = next(nb for nb in graph[curr] if nb != prev and len(graph[nb]) in (2, 3))
        top_row.append(nxt)

    grid = [top_row]
    visited = set(top_row)
    while len(visited) < len(graph):
        prev_row = grid[-1]
        next_row = []
        for node in prev_row:
            below = next(nb for nb in graph[node] if nb not in visited)
            next_row.append(below)
            visited.add(below)
        grid.append(next_row)

    return {node: (r, c) for r, row in enumerate(grid) for c, node in enumerate(row)}


def part_2(input_string: str) -> tuple[int, int]:
    graph = get_complete_graph(input_string)
    coords = build_local_coords(graph)
    targets = {'1': (47, 30), '2': (29, 59), '3': (56, 35)}

    transforms = [
        lambda r, c: (r, c),
        lambda r, c: (r, -c),
        lambda r, c: (-r, c),
        lambda r, c: (-r, -c),
        lambda r, c: (c, r),
        lambda r, c: (c, -r),
        lambda r, c: (-c, r),
        lambda r, c: (-c, -r),
    ]

    for tf in transforms:
        r1, c1 = tf(*coords['1'])
        dx = targets['1'][0] - r1
        dy = targets['1'][1] - c1

        if all(
            (tf(*coords[node])[0] + dx, tf(*coords[node])[1] + dy) == pos
            for node, pos in targets.items()
        ):
            rx, ry = tf(*coords['2026'])
            return rx + dx, ry + dy

    raise ValueError("No valid orientation found")


if __name__ == '__main__':
    with open('../../data/2026/06.txt', 'r') as f:
        string = f.read().strip()

    print(f'Part 1: {part_1(string)}')
    print(f'Part 2: {part_2(string)}')