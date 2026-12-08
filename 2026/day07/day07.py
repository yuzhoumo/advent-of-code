import re
from collections import namedtuple
from enum import Enum


# Not my implemetation, treated as a library call :)
def gaussian_elimination(a, b, tol=1e-12):
    m = len(a)
    n = len(a[0]) if m else 0
    matrix = [list(map(float, row)) + [float(rhs)] for row, rhs in zip(a, b)]
    pivot_cols = []
    row = 0
    for col in range(n):
        if row >= m:
            break
        pivot_row = max(range(row, m), key=lambda r: abs(matrix[r][col]))
        if abs(matrix[pivot_row][col]) < tol:
            continue
        matrix[row], matrix[pivot_row] = matrix[pivot_row], matrix[row]
        pivot = matrix[row][col]
        for j in range(col, n + 1):
            matrix[row][j] /= pivot
        for r in range(m):
            if r != row:
                factor = matrix[r][col]
                if abs(factor) >= tol:
                    for j in range(col, n + 1):
                        matrix[r][j] -= factor * matrix[row][j]

        pivot_cols.append((row, col))
        row += 1
    for r in range(row, m):
        if abs(matrix[r][n]) >= tol:
            raise ValueError("inconsistent system")
    solution = [None] * n
    for r, pcol in pivot_cols:
        if all(abs(matrix[r][j]) < tol for j in range(pcol + 1, n)):
            solution[pcol] = matrix[r][n]
    return solution


Instruction = namedtuple("Instruction", ["id", "op", "params"])


class Op(Enum):
    FROM    = 1
    BETWEEN = 2
    AT      = 3


def parse(input_str):
    lines = input_str.splitlines()
    instructions = []
    p = re.compile(r"^([A-Z]+)\s(is\sat|is\sbetween|is)\s([,\d]+|[A-Z]+\sand\s[A-Z]+|[-+,\d]+\sfrom\s[A-Z]+)$")
    names = set()
    for line in lines:
        match = p.search(line)
        assert match is not None
        name, action, operand = match.groups()
        names.add(name)
        if action == "is":
            delta, other = operand.split(" from ")
            deltas = delta.split(",")
            dx, dy = int(deltas[0]), int(deltas[1])
            instructions.append(Instruction(name, Op.FROM, [other, dx, dy]))
            names.add(other)
        elif action == "is between":
            a, b = operand.split(" and ")
            instructions.append(Instruction(name, Op.BETWEEN, [a, b]))
            names.add(a)
            names.add(b)
        else:
            a, b = operand.split(",")
            instructions.append(Instruction(name, Op.AT, [int(a), int(b)]))
    return names, instructions


def solve(indices, instructions):
    matrix_x, matrix_y = [], []
    consts_x, consts_y = [], []

    for i in instructions:
        row_x, row_y = len(indices) * [0], len(indices) * [0]
        name, op, params = i
        if op == Op.BETWEEN:
            a, b = params
            row_x[indices[a]], row_y[indices[a]] = -1, -1
            row_x[indices[b]], row_y[indices[b]] = -1, -1
            row_x[indices[name]], row_y[indices[name]] = 2, 2

            consts_x.append(0)
            consts_y.append(0)
        elif op == Op.FROM:
            other, dx, dy = params

            row_x[indices[name]], row_y[indices[name]] = 1, 1
            row_x[indices[other]], row_y[indices[other]] = -1, -1

            consts_x.append(dx)
            consts_y.append(dy)
        else:
            row_x[indices[name]], row_y[indices[name]] = 1, 1

            x, y = params
            consts_x.append(x)
            consts_y.append(y)

        matrix_x.append(row_x)
        matrix_y.append(row_y)

    return list(zip(
        gaussian_elimination(matrix_x, consts_x),
        gaussian_elimination(matrix_y, consts_y),
    ))


def main(input_str):
    names, instructions = parse(input_str)
    indices = { name: i for i, name in enumerate(names) }
    solution = solve(indices, instructions)

    print("Part 1:", solution[indices["SHOVEL"]])
    print("Part 2:", solution[indices["X"]])


if __name__ == "__main__":
    with open("input.txt", "r") as f:
        main(f.read().strip())
