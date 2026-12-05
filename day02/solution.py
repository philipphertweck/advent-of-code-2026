from pathlib import Path

position = {"o": 1, "y": 2, "g": 3, "b": 4, "v": 5, "r": 6}

def part1(data: str) -> int:
    path = list(data.strip())
    path_traveled = 0
    current_loc = "r"
    for new_loc in path:
        r_curr = position[current_loc]
        r_new = position[new_loc]
        path_traveled += (r_new - r_curr) % 6 or 6
        current_loc = new_loc

    return path_traveled


def part2(data: str) -> int:
    path = sorted(data.strip(), key=position.get, reverse=True)
    return part1("".join(path))


if __name__ == "__main__":
    data = (Path(__file__).parent / "input.txt").read_text()
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))
