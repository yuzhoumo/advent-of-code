from collections import Counter


def run(program, start=0):
    waypoints = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"
    distance, N = start, len(waypoints)
    for color in program:
        distance += 1
        while waypoints[distance % N] != color:
            distance += 1
    return distance - start


def part1(program):
    return run(program, 0)


def part2(program):
    counts = Counter(list(program))
    distance = position = 0

    for _ in program:
        best_dist, color = 0, None
        for candidate in counts.keys():
            if counts[candidate] == 0:
                continue
            d = run(candidate, position)
            if d > best_dist:
                best_dist = d
                color = candidate

        if color is not None:
            counts[color] -= 1
            position = position + best_dist

        distance += best_dist

    return distance


def main(input_str):
    print("Part 1:", part1(input_str))
    print("Part 2:", part2(input_str))


if __name__ == "__main__":
    with open("input.txt", "r") as f:
        main(f.read().strip())
