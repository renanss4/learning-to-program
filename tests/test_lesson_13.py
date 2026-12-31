"""Expected results of the exercises in lesson 13, matrix diagonals."""

import pytest
from notebooks import ROOT, run_solutions

LESSON = ROOT / 'lessons' / '13-matrix-diagonals.ipynb'


@pytest.mark.parametrize(
    ('exercise', 'function', 'matrix', 'expected'),
    [
        (1, 'media_diagonal_principal', [[1, 2, 3], [3, 2, 1], [2, 3, 6]], 3),
        (1, 'media_diagonal_principal', [[5]], 5),
        (2, 'secundaria_constante', [[1, 2, 4], [3, 4, 1], [4, 0, 9]], True),
        (2, 'secundaria_constante', [[1, 2, 4], [3, 5, 1], [4, 0, 9]], False),
        (2, 'secundaria_constante', [[1, 2, 4], [3, 4, 1], [5, 0, 9]], False),
        (4, 'eh_quadrado_magico', [[8, 0, 7], [4, 5, 6], [3, 10, 2]], True),
        (4, 'eh_quadrado_magico', [[5]], True),
        # Only the rows, the columns, the main diagonal or the secondary one are different
        (4, 'eh_quadrado_magico', [[1, 2, 3], [1, 2, 3], [1, 2, 3]], False),
        (4, 'eh_quadrado_magico', [[2, 2, 2], [1, 2, 3], [3, 2, 2]], False),
        (4, 'eh_quadrado_magico', [[3, 2, 1], [1, 3, 2], [2, 1, 3]], False),
        (4, 'eh_quadrado_magico', [[1, 2, 3], [2, 3, 1], [3, 1, 2]], False),
    ],
)
def test_function_returns_the_expected_value(exercise, function, matrix, expected):
    names = run_solutions(LESSON, last_exercise=exercise)

    assert names[function](matrix) == expected


@pytest.mark.parametrize(
    ('exercise', 'function', 'matrix', 'expected'),
    [
        (
            3,
            'mostrar_multiplicada_pela_principal',
            [[2, 2, 3], [4, 3, 4], [10, 4, 8]],
            ['4 4 6', '12 9 12', '80 32 64'],
        ),
        (
            5,
            'diagonais_com_zero',
            [[1, 0, 2, 0], [5, 1, 0, 3], [0, 6, 1, 0], [7, 0, 8, 1]],
            [
                'A diagonal 1 acima da principal tem o valor 0',
                'A diagonal 2 abaixo da principal tem o valor 0',
                'A diagonal 3 acima da principal tem o valor 0',
            ],
        ),
        (
            5,
            'diagonais_com_zero',
            [[1, 2, 3], [4, 5, 6], [7, 0, 8]],
            ['A diagonal 1 abaixo da principal tem o valor 0'],
        ),
        (
            5,
            'diagonais_com_zero',
            [[1, 2, 3], [4, 5, 0], [6, 7, 8]],
            ['A diagonal 1 acima da principal tem o valor 0'],
        ),
        (5, 'diagonais_com_zero', [[0, 1], [1, 0]], []),
    ],
)
def test_function_prints_the_expected_lines(exercise, function, matrix, expected, capsys):
    names = run_solutions(LESSON, last_exercise=exercise)

    names[function](matrix)

    lines = capsys.readouterr().out.splitlines()
    assert [line.rstrip() for line in lines] == expected
