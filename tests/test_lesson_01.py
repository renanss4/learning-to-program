"""Expected results of the exercises in lesson 1, arithmetic expressions."""

import pytest
from notebooks import ROOT, run_cell, solutions

SOLUTIONS = solutions(ROOT / 'lessons' / '01-arithmetic-expressions.ipynb')


@pytest.mark.parametrize(
    ('exercise', 'expected'),
    [
        (1, ['10', '9', '9.0']),
        (2, ['2.5', '2', '3']),
        (3, ['160']),
        (5, ['90', '31.5']),
        (7, ['11.0', '2.8125']),
        (8, ['22.0']),
        (9, ['12']),
        (10, ['3', '8', '0']),
    ],
)
def test_solution_shows_the_expected_result(exercise, expected):
    assert run_cell(SOLUTIONS[exercise]).splitlines() == expected


@pytest.mark.parametrize(
    ('exercise', 'expected'),
    [
        (4, [3.4667]),
        (6, [5, 5.8310]),
    ],
)
def test_solution_shows_the_expected_approximate_result(exercise, expected):
    results = [float(line) for line in run_cell(SOLUTIONS[exercise]).splitlines()]

    assert results == pytest.approx(expected, abs=0.0001)
