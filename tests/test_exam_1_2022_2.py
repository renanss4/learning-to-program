"""Expected results of exam 1 from 2022/2."""

import pytest
from notebooks import ROOT, run_cell, solutions

EXAM = ROOT / 'exams' / 'exam-1-2022-2.ipynb'
SOLUTIONS = solutions(EXAM)


@pytest.mark.parametrize(
    ('size', 'expected'),
    [
        (2, [' 1', '123', ' 1']),
        (4, ['   1', '  123', ' 12345', '1234567', ' 12345', '  123', '   1']),
    ],
)
def test_question_1_draws_the_figure(size, expected):
    output = run_cell(SOLUTIONS[1], inputs=[size])

    assert output.splitlines()[1:] == expected


@pytest.mark.parametrize(
    ('numbers', 'number', 'expected'),
    [([4, 7, 9, 7], 7, 1), ([4, 7], 4, 0), ([4, 7], 3, -1), ([], 3, -1)],
)
def test_question_2_finds_the_first_index_of_a_number(numbers, number, expected):
    names = {}
    run_cell(SOLUTIONS[2], names)

    assert names['indiceDoElemento'](numbers, number) == expected


@pytest.mark.parametrize(
    ('numbers', 'expected'),
    [
        (
            [1, 1, 4, 5, 1, 5],
            [
                'O elemento 1 repete-se 3 vezes.',
                'O elemento 4 repete-se 1 vez.',
                'O elemento 5 repete-se 2 vezes.',
            ],
        ),
        ([1], ['O elemento 1 repete-se 1 vez.']),
        ([], []),
    ],
)
def test_question_2_shows_how_many_times_each_number_appears(numbers, expected, capsys):
    names = {}
    run_cell(SOLUTIONS[2], names)

    names['mostraQuantidades'](numbers)

    assert capsys.readouterr().out.splitlines() == expected


def test_question_2_does_not_use_a_forbidden_function():
    assert '.append(' not in SOLUTIONS[2]
