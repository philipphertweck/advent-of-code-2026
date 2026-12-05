<div align="center">

# 🎄 Advent of Code 2026

My solutions to [Advent of Code 2026](https://adventofcode.com/2026), written in Python.

![Python](https://img.shields.io/badge/Python-3.14-3776AB?logo=python&logoColor=white)
![uv](https://img.shields.io/badge/uv-managed-DE5FE9?logo=uv&logoColor=white)
![pytest](https://img.shields.io/badge/tested_with-pytest-0A9EDC?logo=pytest&logoColor=white)
![Stars](https://img.shields.io/badge/⭐_stars-4%2F24-FFE66D)

</div>

## ⭐ Progress

| Day | Puzzle | Part 1 | Part 2 | Solution |
|:---:|--------|:------:|:------:|----------|
| 01 | [Day 1](https://adventofcode.com/2026/day/1) | ⭐ | ⭐ | [day01](day01/solution.py) |
| 02 | [Day 2](https://adventofcode.com/2026/day/2) | ⭐ | ⭐ | [day02](day02/solution.py) |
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

1. Save your puzzle input as `day01/input.txt` (gitignored).
2. Implement `part1` / `part2` in `solution.py`.
3. Run it:

```sh
uv run python day01/solution.py
```

4. Once accepted, put the answers into `ANSWER_1` / `ANSWER_2` in `test_solution.py`, so refactors can't break them:

```sh
uv run pytest    # all days; skipped where input.txt is missing
```

## 📁 Structure

```
template/             # copy this for each new day
├── solution.py       # part1(data) / part2(data)
└── test_solution.py  # checks your accepted answers against input.txt
```

> [!NOTE]
> Puzzle text and inputs are not committed, as [requested by the AoC author](https://adventofcode.com/about).
