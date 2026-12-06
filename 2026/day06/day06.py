from collections import deque, defaultdict


def bfs(graph, corners):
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


def part1(graph):
    corners = [node for node in graph if len(graph[node]) == 2]
    return bfs(graph, corners)


def part2(graph):
    pass


def main(input_str):
    graph = defaultdict(set)
    for line in input_str.splitlines():
        a, adj = line.split("-")
        b = adj.split(",")
        graph[a].update(b)
        for bi in b:
            graph[bi].add(a)
    print("Part 1:", part1(graph))
    print("Part 2:", part2(graph))


if __name__ == "__main__":
    with open("input.txt", "r") as f:
        main(f.read().strip())
