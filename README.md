<div align="center">

# 🎄 Advent of Code 2026

My solutions to [Advent of Code 2026](https://adventofcode.com/2026), written in Python.

![Python](https://img.shields.io/badge/Python-3.14-3776AB?logo=python&logoColor=white)
![uv](https://img.shields.io/badge/uv-managed-DE5FE9?logo=uv&logoColor=white)
![pytest](https://img.shields.io/badge/tested_with-pytest-0A9EDC?logo=pytest&logoColor=white)
![Stars](https://img.shields.io/badge/⭐_stars-0%2F24-FFE66D)

</div>

## ⭐ Progress

| Day | Puzzle | Part 1 | Part 2 | Solution |
|:---:|--------|:------:|:------:|----------|
| 01 | [Day 1](https://adventofcode.com/2026/day/1) | | | |
| 02 | [Day 2](https://adventofcode.com/2026/day/2) | | | |
| 03 | [Day 3](https://adventofcode.com/2026/day/3) | | | |
| 04 | [Day 4](https://adventofcode.com/2026/day/4) | | | |
| 05 | [Day 5](https://adventofcode.com/2026/day/5) | | | |
| 06 | [Day 6](https://adventofcode.com/2026/day/6) | | | |
| 07 | [Day 7](https://adventofcode.com/2026/day/7) | | | |
| 08 | [Day 8](https://adventofcode.com/2026/day/8) | | | |
| 09 | [Day 9](https://adventofcode.com/2026/day/9) | | | |
| 10 | [Day 10](https://adventofcode.com/2026/day/10) | | | |
| 11 | [Day 11](https://adventofcode.com/2026/day/11) | | | |
| 12 | [Day 12](https://adventofcode.com/2026/day/12) | | | |

<sub>Each day has two puzzles: Part 2 unlocks after you solve Part 1, and each part earns one ⭐. Mark solved parts with ⭐, link the day's folder in the last column, and bump the stars badge.</sub>

## 🚀 Getting started

```sh
uv sync
```

## 📅 Solving a new day

```sh
cp -r template day01
```

1. Paste the example from the puzzle into `day01/example.txt` and set `EXPECTED_1` / `EXPECTED_2` in `test_solution.py`.
2. Save your puzzle input as `day01/input.txt`.
3. Implement `part1` / `part2` in `solution.py`.

Both `.txt` files are gitignored. Without `example.txt` (e.g. in a fresh clone) the tests are skipped.

```sh
uv run pytest day01                # check against the example
uv run python day01/solution.py    # solve for your input
uv run pytest                      # run all days
```

## 📁 Structure

```
template/            # copy this for each new day
├── solution.py      # part1(data) / part2(data)
└── test_solution.py # tests against example.txt
```

> [!NOTE]
> Puzzle text, examples and inputs are not committed, as [requested by the AoC author](https://adventofcode.com/about).
