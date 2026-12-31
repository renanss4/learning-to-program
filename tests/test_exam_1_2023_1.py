"""Expected results of exam 1 from 2023/1."""

import pytest
from notebooks import ROOT, run_cell, solutions

EXAM = ROOT / 'exams' / 'exam-1-2023-1.ipynb'
SOLUTIONS = solutions(EXAM)


@pytest.mark.parametrize(
    ('size', 'expected'),
    [
        (2, ['1***1', '12*12']),
        (4, ['1*******1', '12*****12', '123***123', '1234*1234']),
    ],
)
def test_question_1_draws_the_figure(size, expected):
    output = run_cell(SOLUTIONS[1], inputs=[size])

    assert output.splitlines()[1:] == expected


@pytest.mark.parametrize(
    ('numbers', 'number', 'expected'),
    [([1, 1, 4, 5, 1, 5], 5, 2), ([0, 9, 2, 1, 0], 3, 0), ([0, 9, 2, 1, 0], 1, 1)],
)
def test_question_2_counts_a_number(numbers, number, expected):
    names = {}
    run_cell(SOLUTIONS[2], names)

    assert names['quantidades'](numbers, number) == expected


@pytest.mark.parametrize(
    ('numbers', 'expected'),
    [
        ([2, 3, 4, 1, 3, 1, 0], [3, 1, 1]),
        ([0, 9, 2, 1], []),
        ([0, 9, 2, 1, 9], [9, 9]),
        ([5, 7, 5, 7, 7], [5, 7, 5]),
        ([], []),
    ],
)
def test_question_2_keeps_only_the_repeated_numbers(numbers, expected):
    names = {}
    run_cell(SOLUTIONS[2], names)

    assert names['apenasRepetidos'](numbers) == expected
