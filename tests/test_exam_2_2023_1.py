"""Expected results of exam 2 from 2023/1."""

from calendar import monthrange

import pytest
from notebooks import ROOT, run_solutions, solutions

EXAM = ROOT / 'exams' / 'exam-2-2023-1.ipynb'


@pytest.mark.parametrize(
    ('matrix', 'expected'),
    [
        ([[1, 1, -4], [2, -1, -2], [3, -2, 1]], [1, -4]),
        ([[1, 2, 4], [2, 1, 2], [3, 1, 1]], [2, 4]),
        (
            [[1, 2, 3, 4, 6], [1, 2, 4, 5, 7], [1, 2, 5, 7, 8], [0, 5, 7, 1, 9], [1, 2, 5, 7, 8]],
            [9, 8, 7, 6],
        ),
        ([[8, -3, 1], [4, -4, 2]], []),
    ],
)
def test_question_1_finds_the_largest_of_each_diagonal(matrix, expected):
    names = run_solutions(EXAM, last_exercise=1)

    assert names['maiores_das_diagonais'](matrix) == expected


@pytest.mark.parametrize(
    ('day', 'month', 'year', 'expected'),
    [
        (3, 4, 2023, '3/4/2023'),
        (1, 1, 1901, '1/1/1901'),
        (31, 12, 2023, '31/12/2023'),
        (0, 1, 2023, '26/6/2023'),
        (31, 4, 2023, '26/6/2023'),
        (29, 2, 2023, '26/6/2023'),
        (1, 0, 2023, '26/6/2023'),
        (1, 13, 2023, '26/6/2023'),
        (1, 1, 1900, '26/6/2023'),
    ],
)
def test_question_2_uses_a_default_when_the_date_is_invalid(day, month, year, expected):
    date_class = run_solutions(EXAM, last_exercise=2)['Data']

    assert str(date_class(day, month, year)) == expected


@pytest.mark.parametrize('month', range(1, 13))
def test_question_2_knows_the_last_day_of_each_month(month):
    date_class = run_solutions(EXAM, last_exercise=2)['Data']
    last_day = monthrange(2023, month)[1]

    assert str(date_class(last_day, month, 2023)) == f'{last_day}/{month}/2023'
    assert str(date_class(last_day + 1, month, 2023)) == '26/6/2023'


def test_question_2_has_default_values():
    assert str(run_solutions(EXAM, last_exercise=2)['Data']()) == '1/1/2023'


def test_question_3_creates_a_new_default_date_for_each_student():
    names = run_solutions(EXAM, last_exercise=3)
    first, second = names['Bolsista']('1', 8.5), names['Bolsista']('2', 9)

    assert [first.obtemMatricula(), first.obtemIAA()] == ['1', 8.5]
    assert str(first._dataInicio) == '26/6/2026'
    assert first._dataInicio is not second._dataInicio
    assert str(names['Bolsista']('3', 7, names['Data'](1, 2, 2024))._dataInicio) == '1/2/2024'


def test_question_4_finds_the_students_above_a_grade():
    names = run_solutions(EXAM, last_exercise=4)
    registry = names['Cadastro']()
    students = [names['Estudante']('1', 7), names['Bolsista']('2', 8), names['Estudante']('3', 9)]
    for student in students:
        registry.adicionaEst(student)

    assert registry.obtemEstudantesIAA(7) == students[1:]
    assert registry.obtemEstudantesIAA(9) == []


def test_solutions_do_not_use_a_forbidden_function():
    assert not any('.append(' in source for source in solutions(EXAM).values())
