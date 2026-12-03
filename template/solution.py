from pathlib import Path


def part1(data: str) -> int:
    lines = data.strip().splitlines()
    return 0


def part2(data: str) -> int:
    lines = data.strip().splitlines()
    return 0


if __name__ == "__main__":
    data = (Path(__file__).parent / "input.txt").read_text()
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))
