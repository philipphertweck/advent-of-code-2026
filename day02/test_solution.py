from pathlib import Path

import pytest

from .solution import part1, part2

INPUT = Path(__file__).parent / "input.txt"

# Fill in your accepted answers so later refactors can't silently break them.
ANSWER_1 = 3690
ANSWER_2 = 6115

# input.txt is gitignored, so these skip in a fresh clone
pytestmark = pytest.mark.skipif(not INPUT.exists(), reason="input.txt missing")


@pytest.mark.skipif(ANSWER_1 is None, reason="ANSWER_1 not filled in yet")
def test_part1():
    assert part1(INPUT.read_text()) == ANSWER_1


@pytest.mark.skipif(ANSWER_2 is None, reason="ANSWER_2 not filled in yet")
def test_part2():
    assert part2(INPUT.read_text()) == ANSWER_2


def test_part1_example0():
    assert part1("obbvb") == 16


def test_part1_example1():
    assert part1("roygbv") == 11


def test_part1_example2():
    assert part1("vbgyor") == 30


def test_part1_example3():
    assert part1("vvvvvv") == 35


def test_part2_example0():
    assert part2("rybryb") == 32


def test_part2_example1():
    assert part2("vrvbvg") == 33


def test_part2_example2():
    assert part2("groovyyoyo") == 55


def test_part2_example3():
    assert part2("roygbvroygbvroygbv") == 103
