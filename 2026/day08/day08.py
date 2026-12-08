import math


def pos(seed, i):
    len_seed = len(seed)
    while i > len_seed:
        # step N increases length by 1+2+3+4... aka (N * (N + 1)) / 2
        # we want max step such that (step * (step + 1)) // 2 + len_seed < i
        # use quadratic formula instead of checking each step up to i
        step = (math.isqrt(8 * (i - len_seed) - 7) + 1) // 2
        prev_step = step - 1 # last step that doesn't make string longer than i
        prev_len = (prev_step * (prev_step + 1)) // 2 + len_seed

        pos_in_latest_chunk = i - prev_len
        pos_in_reversed_chunk = step - pos_in_latest_chunk + 1
        i = prev_step + pos_in_reversed_chunk

    return seed[i-1]


def part1(seed, start, length):
    buffer, i = list(seed), 1
    while len(buffer) < (start + length):
        n_reversed = list(reversed(buffer[i-1:i+i-1]))
        buffer.extend(n_reversed)
        i += 1
    return "".join(buffer[start-1:start-1+length])


def part2(seed, start, length):
    return "".join([pos(seed, i) for i in range(start, start + length)])


def main(input_str):
    seed, start, length = [line.split(":")[1].strip() for line in input_str.splitlines()]
    start, length = int(start), int(length)

    print("Part 1:", part1(seed, start, length))
    print("Part 2:", part2(seed, start + 100000000000000, length))


if __name__ == "__main__":
    with open("input.txt", "r") as f:
        main(f.read().strip())
