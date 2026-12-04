def first_n_repeats(n, barcode):
    seq, i = list(barcode[:n]), 0
    while i < len(barcode):
        for j, color in enumerate(seq):
            if i >= len(barcode):
                break
            elif color == '?':
                seq[j] = barcode[i]
                i += 1
            elif barcode[i] != '?' and color != barcode[i]:
                return False
            else:
                i += 1
    return True


def part1(barcodes):
    total = 0
    for b in barcodes:
        for i in range(1, len(b) + 1):
            if first_n_repeats(i, b):
                total += i
                break
    return total


def part2(barcode):
    for i in range(1, len(barcode) + 1):
        if first_n_repeats(i, barcode):
            return i
    return len(barcode)


def main(input_str):
    print("Part 1:", part1(input_str.splitlines()))
    print("Part 2:", part2(''.join(input_str.replace('\n', ''))))


if __name__ == "__main__":
    with open("input.txt", "r") as f:
        main(f.read().strip())
