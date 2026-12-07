import re
from collections import namedtuple
from enum import Enum


Instruction = namedtuple("Instruction", ["op", "params"])


class Op(Enum):
    AT      = 0
    FROM    = 1
    BETWEEN = 2


def parse(instructions):
    parsed = {}
    p = re.compile(r"^([A-Z]+)\s(is\sat|is\sbetween|is)\s([,\d]+|[A-Z]+\sand\s[A-Z]+|[-+,\d]+\sfrom\s[A-Z]+)$")
    for inst in instructions:
        match = p.search(inst)
        assert match is not None
        name, action, operand = match.groups()
        if action == "is":
            delta, other = operand.split(" from ")
            deltas = delta.split(",")
            dx, dy = int(deltas[0]), int(deltas[1])
            parsed[name] = Instruction(Op.FROM, (other, dx, dy))
        elif action == "is at":
            x, y = operand.split(",")
            parsed[name] = Instruction(Op.AT, (int(x), int(y)))
        else:
            a, b = operand.split(" and ")
            parsed[name] = Instruction(Op.BETWEEN, (a, b))
    return parsed


def part1(instructions, target):
    positions = {}
    stack = [target]

    while stack:
        print(stack)
        name = stack.pop()
        instruction = instructions[name]

        if name not in instructions:
            return

        if name in positions:
            continue

        match instruction.op:
            case Op.AT:
                positions[name] = instruction.params
            case Op.FROM:
                other, dx, dy = instruction.params
                if other in positions:
                    x, y = positions[other]
                    positions[name] = (x + dx, y + dy)
                else:
                    stack.append(name)
                    stack.append(other)
            case Op.BETWEEN:
                a, b = instruction.params
                if a in positions and b in positions:
                    xa, ya = positions[a]
                    xb, yb = positions[b]
                    positions[name] = ((xa + xb) // 2, (ya + yb) // 2)
                else:
                    stack.append(name)
                    stack.extend(n for n in [a, b] if n not in positions)

    return positions[target]


def part2():
    pass


def main(input_str):
    instructions = parse(input_str.splitlines())
    print("Part 1:", part1(instructions, "SHOVEL"))
    print("Part 2:", part1(instructions, "X"))


if __name__ == "__main__":
    with open("input.txt", "r") as f:
        main(f.read().strip())
