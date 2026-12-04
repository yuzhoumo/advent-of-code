def squares(grid, r, c):
    total = 0
    for side_len in range(1, min(len(grid) - r, len(grid[0]) - c)):
        total += grid[r+side_len][c+side_len] == "#" and \
                 grid[r+side_len][c] == "#" and \
                 grid[r][c+side_len] == "#"
    return total


def rotated_squares(grid, r, c):
    rows, cols = len(grid), len(grid[0])
    total = 0
    for nr in range(1, rows - r):
        for nc in range(1, cols - c):
            r1, c1 = r+nr, c+nc       # top right
            r2, c2 = r+nc, c-nr       # bottom left
            r3, c3 = r+nc+nr, c-nr+nc # bottom right
            total += r1 < rows and r2 < rows and r3 < rows and \
                     c1 < cols and 0 <= c2 < cols and 0 <= c3 < cols and \
                     grid[r1][c1] == "#" and \
                     grid[r2][c2] == "#" and \
                     grid[r3][c3] == "#"
    return total


def part1(grid):
    total = 0
    for r, row in enumerate(grid):
        for c, val in enumerate(row):
            if val == "#":
                total += squares(grid, r, c)
    return total


def part2(grid):
    total = 0
    for r, row in enumerate(grid):
        for c, val in enumerate(row):
            if val == "#":
                total += squares(grid, r, c) + rotated_squares(grid, r, c)
    return total


def main(input_str):
    grid = [line.strip() for line in input_str.splitlines()]
    print("Part 1:", part1(grid))
    print("Part 2:", part2(grid))


if __name__ == "__main__":
    with open("input.txt", "r") as f:
        main(f.read().strip())
