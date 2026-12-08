import re
from enum import Enum


# Not my implementation, treat as library call :)
def gauss_jordan(A, B, tol=1e-12):
    m = len(A)
    n = len(A[0]) if m else 0
    k = len(B[0]) if m else 0
    matrix = [list(map(float, row)) + list(map(float, rhs)) for row, rhs in zip(A, B)]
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
        for j in range(col, n + k):
            matrix[row][j] /= pivot
        for r in range(m):
            if r != row:
                factor = matrix[r][col]
                if abs(factor) >= tol:
                    for j in range(col, n + k):
                        matrix[r][j] -= factor * matrix[row][j]
        pivot_cols.append((row, col))
        row += 1
    for r in range(row, m):
        if any(abs(matrix[r][n + c]) >= tol for c in range(k)):
            raise ValueError("inconsistent system")
    solution = [[None] * k for _ in range(n)]
    for r, pcol in pivot_cols:
        if all(abs(matrix[r][j]) < tol for j in range(pcol + 1, n)):
            solution[pcol] = matrix[r][n:]
    return solution


class Op(Enum):
    FROM = 1
    BETWEEN = 2
    AT = 3


def parse(input_str):
    p = re.compile(r"^([A-Z]+)\s(is\sat|is\sbetween|is)\s([,\d]+|[A-Z]+\sand\s[A-Z]+|[-+,\d]+\sfrom\s[A-Z]+)$")
    instructions, names = [], set()

    for line in input_str.splitlines():
        match = p.search(line)
        assert match is not None

        symbol, action, operand = match.groups()
        names.add(symbol)

        if action == "is":
            delta, other = operand.split(" from ")
            dx, dy = [int(d) for d in delta.split(",")]
            instructions.append((symbol, Op.FROM, [other, dx, dy]))
            names.add(other)
        elif action == "is between":
            ends = operand.split(" and ")
            instructions.append((symbol, Op.BETWEEN, ends))
            names.update(ends)
        else:
            coords = [int(coord) for coord in operand.split(",")]
            instructions.append((symbol, Op.AT, coords))

    symbols = { name: i for i, name in enumerate(names) }
    return instructions, symbols


def solve(instructions, symbols):
    n_rows, n_cols = len(instructions), len(symbols)
    A = [[0] * n_cols for _ in range(n_rows)]
    B = [[0, 0] for _ in range(n_rows)]

    for i, instruction in enumerate(instructions):
        row = A[i]
        name, op, params = instruction

        match op:
            case op.BETWEEN:
                end1, end2 = params
                row[symbols[end1]] = -1
                row[symbols[name]] = 2
                row[symbols[end2]] = -1

            case op.FROM:
                other, dx, dy = params
                row[symbols[name]] = 1
                row[symbols[other]] = -1
                B[i][0] = dx
                B[i][1] = dy

            case op.AT:
                x, y = params
                row[symbols[name]] = 1
                B[i][0] = x
                B[i][1] = y

    return gauss_jordan(A, B)


def main(input_str):
    instructions, symbols = parse(input_str)
    solution = solve(instructions, symbols)
    shovel, x = solution[symbols["SHOVEL"]], solution[symbols["X"]]

    print(f"Part 1: {shovel[0]:.0f},{shovel[1]:.0f}")
    print(f"Part 2: {x[0]:.0f},{x[1]:.0f}")


if __name__ == "__main__":
    with open("input.txt", "r") as f:
        main(f.read().strip())
