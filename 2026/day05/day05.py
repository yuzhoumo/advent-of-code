from collections import deque


def compute(button, display):
    if button.isnumeric():
        return display * 10 + int(button)
    if button[0] == "*":
        return display * int(button[1:])
    if button[0] == "/":
        return display // int(button[1:])
    if "->" in button:
        old, new = button.split("->")
        return int(str(display).replace(old, new))
    if button == "oct":
        return int(str(oct(display))[2:])
    return display // 10


def part1(buttons):
    dq = deque([(0, 3)])
    nums = set()

    while dq:
        display, n = dq.popleft()
        if n == 0:
            continue
        for b in buttons:
            d = compute(b, display)
            if display != d:
                nums.add(d)
                dq.append((d, n-1))

    return sum(nums)


def part2(buttons):
    dq = deque([0])
    nums = set()

    while dq:
        display = dq.popleft()
        for b in buttons:
            d = compute(b, display)
            if len(str(d)) <= 4 and display != d and d not in nums:
                dq.append(d)
                nums.add(d)

    return sum(nums)


def main(input_str):
    tokens = input_str.strip().split(" ")
    buttons = [t[1:-1] for t in tokens]
    print("Part 1:", part1(buttons))
    print("Part 2:", part2(buttons))


if __name__ == "__main__":
    with open("input.txt", "r") as f:
        main(f.read().strip())
