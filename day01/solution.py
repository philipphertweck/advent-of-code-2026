from pathlib import Path
from collections import Counter


def multiply(data):
    val = 1
    for (k, _) in data:
        val *= int(k)
    return val


def part1(data: str) -> int:
    lines = data.strip().splitlines()
    most_commons = Counter(lines).most_common(3)
    return multiply(most_commons)


def part2(data: str) -> int:
    lines = data.strip().splitlines()
    least_common = Counter(lines).most_common()[:-3-1:-1]
    return multiply(least_common)


if __name__ == "__main__":
    data = (Path(__file__).parent / "input.txt").read_text()
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))
