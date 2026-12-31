"""Expected results of the exercises in lesson 3, relational and logical expressions."""

import pytest
from notebooks import ROOT, run_cell, solutions

SOLUTIONS = solutions(ROOT / 'lessons' / '03-relational-logical-expressions.ipynb')


@pytest.mark.parametrize(
    ('exercise', 'inputs', 'expected'),
    [
        (1, [5, 9], 'True'),
        (1, [5, -1], 'False'),
        (1, [5, 5], 'False'),
        (2, [1, 4], 'True'),
        (2, [4, 1], 'True'),
        (2, [1, -5], 'False'),
        (2, [-1, 5], 'False'),
        (2, [0, 5], 'False'),
        (2, [5, 0], 'False'),
        (3, [0.5], 'True'),
        (3, [0], 'False'),
        (3, [1], 'False'),
        (4, [1, 5, 9], 'True'),
        (4, [1, 5, 1], 'False'),
        (4, [1, 1, 5], 'False'),
        (4, [5, 1, 1], 'False'),
        (5, [1, 2, 3], 'True'),
        (5, [2, 1, 3], 'False'),
        (5, [1, 3, 2], 'False'),
        (5, [1, 1, 2], 'False'),
        (5, [1, 2, 2], 'False'),
        (6, [10], 'True'),
        (6, [7], 'False'),
        (6, [0], 'True'),
        (7, [4739], 'True'),
        (7, [4729], 'False'),
        (7, [1300], 'False'),
    ],
)
def test_solution_shows_the_expected_result(exercise, inputs, expected):
    output = run_cell(SOLUTIONS[exercise], inputs=inputs)

    assert output.splitlines()[-1] == expected
