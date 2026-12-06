from collections import deque, defaultdict


def distance(graph, a, b):
    dq = deque([(a, 0)])
    seen = set()
    while dq:
        curr, dist = dq.popleft()
        if curr == b:
            return dist
        if curr not in seen:
            seen.add(curr)
            for neighbor in graph[curr]:
                dq.append((neighbor, dist + 1))
    return -1


def equal_dist_nodes(graph, target_dist, a):
    dq = deque([(a, 0)])
    seen = set()
    nodes = set()
    while dq:
        curr, dist = dq.popleft()
        if curr not in seen:
            if dist == target_dist:
                nodes.add(curr)
            seen.add(curr)
            for neighbor in graph[curr]:
                dq.append((neighbor, dist + 1))
    return nodes


def part1(graph):
    corners = []
    for node in graph:
        if len(graph[node]) == 2:
            corners.append(node)

    md = min(distance(graph, corners[0], corners[1]),
             distance(graph, corners[0], corners[2]))

    c0 = equal_dist_nodes(graph, md, corners[0])
    c1 = equal_dist_nodes(graph, md, corners[1])
    c2 = equal_dist_nodes(graph, md, corners[2])
    c3 = equal_dist_nodes(graph, md, corners[3])

    for node in c0:
        if node in c1 and node in c2 and node in c3:
            return node


def part2():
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
    print("Part 2:", part2())


if __name__ == "__main__":
    with open("input.txt", "r") as f:
        main(f.read().strip())
