from pathlib import Path

import pytest

from .solution import part1, part2

INPUT = Path(__file__).parent / "input.txt"

# Fill in your accepted answers so later refactors can't silently break them.
ANSWER_1 = 43117448
ANSWER_2 = 9623400

# input.txt is gitignored, so these skip in a fresh clone
pytestmark = pytest.mark.skipif(not INPUT.exists(), reason="input.txt missing")


@pytest.mark.skipif(ANSWER_1 is None, reason="ANSWER_1 not filled in yet")
def test_part1():
    assert part1(INPUT.read_text()) == ANSWER_1


@pytest.mark.skipif(ANSWER_2 is None, reason="ANSWER_2 not filled in yet")
def test_part2():
    assert part2(INPUT.read_text()) == ANSWER_2
