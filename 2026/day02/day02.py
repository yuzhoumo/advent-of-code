from collections import Counter


def run(program, start=0):
    waypoints = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"
    position, N = start, len(waypoints)
    for color in program:
        position += 1
        while waypoints[position % N] != color:
            position += 1
    return position - start


def part1(program):
    return run(program)


def part2(program):
    counts = Counter(list(program))
    total_dist = position = 0

    for _ in program:
        best_dist, color = 0, None
        for candidate in counts.keys():
            if counts[candidate] == 0:
                continue
            dist = run(candidate, position)
            if dist > best_dist:
                best_dist = dist
                color = candidate

        if color is not None:
            counts[color] -= 1
            position = position + best_dist

        total_dist += best_dist

    return total_dist


def main(input_str):
    print("Part 1:", part1(input_str))
    print("Part 2:", part2(input_str))


if __name__ == "__main__":
    with open("input.txt", "r") as f:
        main(f.read().strip())
