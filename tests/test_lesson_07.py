"""Expected results of the exercises in lesson 7, nested loops."""

import pytest
from notebooks import ROOT, run_cell, solutions

SOLUTIONS = solutions(ROOT / 'lessons' / '07-nested-loops.ipynb')


def times_table(number):
    lines = [f'{number} x {factor} = {number * factor}' for factor in range(1, 11)]
    return [f'Tabuada do {number}:', *lines]


@pytest.mark.parametrize(
    ('exercise', 'inputs', 'expected'),
    [
        (1, [2, 4], times_table(2) + times_table(3) + times_table(4)),
        (1, [5, 5], times_table(5)),
        (1, [6, 2], []),
        (2, [3, 3, 4, 0], ['Somatório dos fatoriais: 31']),
        (2, [1, 5], ['Somatório dos fatoriais: 120']),
        (2, [0], ['Somatório dos fatoriais: 0']),
        (3, [4], ['*', '**', '***', '****']),
        (3, [1], ['*']),
        (4, [4], ['*', '**', '***', '****', '***', '**', '*']),
        (4, [1], ['*']),
    ],
)
def test_solution_shows_the_expected_result(exercise, inputs, expected):
    output = run_cell(SOLUTIONS[exercise], inputs=inputs)

    # The first lines are the prompts, one for each input
    assert output.splitlines()[len(inputs) :] == expected
