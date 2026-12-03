from pathlib import Path

import pytest

from .solution import part1, part2

# Fill in the expected example answers from the puzzle text to enable the tests.
EXPECTED_1 = None
EXPECTED_2 = None


@pytest.fixture
def example():
    path = Path(__file__).parent / "example.txt"
    # example.txt is gitignored (AoC puzzle text), so it's missing in a fresh clone
    if not path.exists() or not path.read_text().strip():
        pytest.skip("example.txt missing or empty")
    return path.read_text()


@pytest.mark.skipif(EXPECTED_1 is None, reason="EXPECTED_1 not filled in yet")
def test_part1(example):
    assert part1(example) == EXPECTED_1


@pytest.mark.skipif(EXPECTED_2 is None, reason="EXPECTED_2 not filled in yet")
def test_part2(example):
    assert part2(example) == EXPECTED_2
