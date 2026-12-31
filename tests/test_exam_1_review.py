"""Expected results of the review exercises for exam 1."""

import pytest
from notebooks import ROOT, run_cell, solutions

EXAM = ROOT / 'exams' / 'exam-1-review.ipynb'
SOLUTIONS = solutions(EXAM)


@pytest.mark.parametrize(
    ('exercise', 'inputs', 'expected'),
    [
        (1, [1], ['1']),
        (1, [2], ['1', '123', '1']),
        (1, [4], ['1', '123', '12345', '1234567', '12345', '123', '1']),
        (2, [1], ['1']),
        (2, [2], ['1', '121', '1']),
        (2, [4], ['1', '121', '12321', '1234321', '12321', '121', '1']),
        (3, [5, 1], ['intervalo inválido']),
        (3, [1, 3], ['intervalo inválido']),
        (3, [1, 4, 0], ['quantidade inválida']),
        (3, [1, 4, 1, 2], ['2']),
        (3, [1, 10, 2, 0, 11], ['nenhum número']),
        (3, [1, 10, 2, 1, 10], ['10 1']),
        (3, [1, 10, 3, 2, 5, 7], ['7 5']),
        (3, [1, 10, 3, 9, 6, 4], ['9 6']),
        (3, [1, 10, 3, 9, 4, 6], ['9 6']),
        (3, [1, 10, 4, 4, 30, 4, 4], ['4']),
        (3, [1, 10, 4, 9, 6, 6, 9], ['9 6']),
        (3, [-5, 5, 2, 0, -3], ['0 -3']),
        (4, [10, 13, 25, 37, 8, -555], ['Somatório: 18']),
        (4, [-17, -4, -555], ['Somatório: -4']),
        (4, [-555], ['Somatório: 0']),
    ],
)
def test_solution_shows_the_expected_result(exercise, inputs, expected):
    output = run_cell(SOLUTIONS[exercise], inputs=inputs)

    # The first lines are the prompts, one for each input
    assert output.splitlines()[len(inputs) :] == expected
