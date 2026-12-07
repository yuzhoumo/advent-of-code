from collections import deque, defaultdict


def shortest_paths(graph, node, dist=False):
    dq = deque([[node]])
    seen = set()
    paths = {}
    while dq:
        path = dq.popleft()
        curr = path[-1]
        if curr not in seen:
            paths[curr] = len(path) - 1 if dist else path
            seen.add(curr)
            for neighbor in graph[curr]:
                dq.append(path + [neighbor])
    return paths


def part1(graph, corners):
    dq = deque(corners)
    seen = set()
    last = None
    while dq:
        for _ in range(len(dq)):
            curr = dq.popleft()
            if curr not in seen:
                last = curr
                seen.add(curr)
                for neighbor in graph[curr]:
                    dq.append(neighbor)
    return last


def part2(graph, corners, knowns, target):
    paths = [shortest_paths(graph, c) for c in corners]

    # try each rotation of the square (corner i at the origin)
    for i in range(4):

        # shortest paths from origin corner to other 3 corners
        candidates = [
            paths[i][corners[(i+1)%4]],
            paths[i][corners[(i+2)%4]],
            paths[i][corners[(i+3)%4]],
        ]

        # pick the 2 corners which are on the same edge as the origin corner
        side_len = len(min(candidates, key=len)) - 1
        edges = [c for c in candidates if len(c) - 1 == side_len]
        assert len(edges) == 2

        # try each mirror orientation of the edges (swap x, y axes)
        for j in range(2):
            relative_coords = {}
            for node in [*knowns.keys(), target]:
                distances = shortest_paths(graph, node, True)
                x = min(distances[node] for node in edges[j])
                y = min(distances[node] for node in edges[1-j])
                relative_coords[node] = (x, y)

            # check translation from known points all have the same deltas,
            # then apply the same translation to the target
            deltas = [
                (coords[0] - relative_coords[node][0], coords[1] - relative_coords[node][1])
                for node, coords in knowns.items()
            ]
            if all(d == deltas[0] for d in deltas):
                rx, ry = relative_coords[target]
                return f"{rx + deltas[0][0]},{ry + deltas[0][1]}"


def main(input_str):
    graph = defaultdict(set)
    for line in input_str.splitlines():
        a, adj = line.split("-")
        b = adj.split(",")
        graph[a].update(b)
        for bi in b:
            graph[bi].add(a)

    corners = [node for node in graph if len(graph[node]) == 2]
    assert len(corners) == 4

    # part 2 puzzle input
    knowns = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}
    target = "2026"

    print("Part 1:", part1(graph, corners))
    print("Part 2:", part2(graph, corners, knowns, target))


if __name__ == "__main__":
    with open("input.txt", "r") as f:
        main(f.read().strip())
