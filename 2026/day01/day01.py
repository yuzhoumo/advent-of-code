from collections import Counter
import math


def freq_sort_n(nums, reverse=False):
    counts = Counter(nums)
    ordered = sorted(counts.items(), key=lambda x: x[1], reverse=reverse)
    return [pair[0] for pair in ordered]


def part1(nums):
    return math.prod(freq_sort_n(nums, reverse=True)[:3])


def part2(nums):
    return math.prod(freq_sort_n(nums, reverse=False)[:3])


def main(input_str):
    nums = [int(line) for line in input_str.splitlines()]
    print("Part 1:", part1(nums))
    print("Part 2:", part2(nums))


if __name__ == "__main__":
    with open("input.txt", "r") as f:
        main(f.read())
