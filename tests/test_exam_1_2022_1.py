"""Expected results of exam 1 from 2022/1."""

import pytest
from notebooks import ROOT, run_cell, solutions

EXAM = ROOT / 'exams' / 'exam-1-2022-1.ipynb'
SOLUTIONS = solutions(EXAM)


@pytest.mark.parametrize(
    ('question', 'inputs', 'expected'),
    [
        (1, [123], ['321']),
        (1, [7], ['7']),
        (1, [98702345], ['54320789']),
        (2, [2], [' *', '**']),
        (2, [5], ['    *', '   **', '  ***', ' ****', '*****']),
    ],
)
def test_solution_shows_the_expected_result(question, inputs, expected):
    output = run_cell(SOLUTIONS[question], inputs=inputs)

    # The first lines are the prompts, one for each input
    assert output.splitlines()[len(inputs) :] == expected


@pytest.mark.parametrize(
    ('numbers', 'expected'),
    [
        ([2, 3, 4, 1, 3, 1, 0], [2, 3, 4, 1, 0, 4]),
        ([0, 9, 2, 1], [0, 9, 2, 1, 9]),
        ([-5, -2, -8], [-5, -2, -8, -2]),
        ([-2, -5], [-2, -5, -2]),
        ([5, 5], [5, 5]),
        ([], []),
    ],
)
def test_question_3_removes_repeated_numbers_and_finds_the_largest(numbers, expected):
    names = {}
    run_cell(SOLUTIONS[3], names)

    assert names['semRepetidos'](numbers) == expected


@pytest.mark.parametrize(
    ('numbers', 'expected'),
    [
        ([3, 2, 3], ['elementos sem repetição: 3, 2', 'maior dentre os elementos: 3']),
        ([], ['elementos sem repetição: lista vazia', 'maior dentre os elementos: nenhum']),
    ],
)
def test_question_3_shows_the_result(numbers, expected, capsys):
    names = {}
    run_cell(SOLUTIONS[3], names)

    names['mostrar'](numbers)

    assert capsys.readouterr().out.splitlines() == expected
