from pathlib import Path


distances_from_r = {"o": 1, "y": 2, "g": 3, "b": 4, "v": 5, "r": 6}


def part1(data: str) -> int:
    path = list(data)
    path_traveled = 0
    current_loc = "r"
    for new_loc in path:
        r_curr = distances_from_r[current_loc]
        r_new = distances_from_r[new_loc]
        if r_curr < r_new:
            path_traveled += abs(r_curr - r_new)
        else:
            path_traveled += distances_from_r["r"] + r_new - r_curr
        current_loc = new_loc

    return path_traveled


def part2(data: str) -> int:
    lines = data.strip().splitlines()
    return 0


if __name__ == "__main__":
    data = (Path(__file__).parent / "input.txt").read_text()
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))
