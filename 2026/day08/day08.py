def part1(seed, start, length):
    buffer, i = list(seed), 1
    while len(buffer) < (start + length):
        n_reversed = list(reversed(buffer[i-1:i+i-1]))
        buffer.extend(n_reversed)
        i += 1
    return "".join(buffer[start-1:start-1+length])


def part2(seed, start, length):
    len_seed = len(seed)

    def pos(i):
        while i > len_seed:
            step = 1
            while (step * (step + 1)) // 2 + len_seed < i:
                step += 1

            prev_step = step - 1
            prev_len = (prev_step * (prev_step + 1)) // 2 + len_seed

            i = prev_step + step - (i - prev_len) + 1

        return seed[i-1]

    return ''.join([pos(i) for i in range(start, start + length)])


def main(input_str):
    seed, start, length = [line.split(":")[1].strip() for line in input_str.splitlines()]
    start, length = int(start), int(length)

    print("Part 1:", part1(seed, start, length))
    print("Part 2:", part2(seed, start + 100000000000000, length))


if __name__ == "__main__":
    with open("input.txt", "r") as f:
        main(f.read().strip())
