"""Expected results of the exercises in lesson 12, creating matrices."""

from copy import deepcopy

import pytest
from notebooks import ROOT, run_solutions

LESSON = ROOT / 'lessons' / '12-creating-matrices.ipynb'


@pytest.mark.parametrize(
    ('exercise', 'function', 'arguments', 'expected'),
    [
        (1, 'matriz_de_zeros', [2, 3], [[0, 0, 0], [0, 0, 0]]),
        (1, 'matriz_de_zeros', [1, 1], [[0]]),
        (3, 'dimensoes', [[[1, 2, 3], [4, 5, 6]]], [2, 3]),
        (3, 'dimensoes', [[[1]]], [1, 1]),
        (3, 'dimensoes', [[[1, 2, 3], [4, 5]]], None),
        (3, 'dimensoes', [[[1, 2], [3, 4], [5, 6, 7]]], None),
        (4, 'somar_matrizes', [[[1, 2], [3, 4]], [[10, 20], [30, 40]]], [[11, 22], [33, 44]]),
        (4, 'somar_matrizes', [[[1, 2], [3, 4]], [[1, 2]]], False),
        (4, 'somar_matrizes', [[[1, 2], [3]], [[1, 2], [3]]], False),
        (
            5,
            'multiplicar_fora_da_diagonal',
            [[[1, 2, 3], [4, 5, 6], [7, 8, 9]]],
            [[0, 20, 30], [40, 0, 60], [70, 80, 0]],
        ),
        (
            6,
            'transformar_colunas',
            [[[1, 5, -3], [5, 4, 3], [10, 1, -4]]],
            [[10, 120, 3], [50, 24, 3], [100, 1, 4]],
        ),
        (
            7,
            'maiores_e_menores',
            [[[3, 6, 2], [8, 1, 7], [4, 5, 9]]],
            [[6, 8, 9], [3, 1, 2]],
        ),
        (
            7,
            'maiores_e_menores',
            [[[9, 1, 2], [3, 4, 8], [5, 7, 0]]],
            [[9, 8, 7], [3, 1, 0]],
        ),
        (7, 'maiores_e_menores', [[[5]]], [[5], [5]]),
        (7, 'maiores_e_menores', [[[1, 2, 3], [4, 5, 6]]], None),
        (
            8,
            'multiplicar_pela_secundaria',
            [[[1, 2, 3], [4, 5, 6], [7, 8, 9]]],
            [[3, 6, 9], [20, 25, 30], [49, 56, 63]],
        ),
    ],
)
def test_function_returns_a_new_value(exercise, function, arguments, expected):
    names = run_solutions(LESSON, last_exercise=exercise)
    original_arguments = deepcopy(arguments)

    assert names[function](*arguments) == expected
    assert arguments == original_arguments


def test_rows_of_the_zero_matrix_are_independent():
    matrix = run_solutions(LESSON, last_exercise=1)['matriz_de_zeros'](2, 2)

    matrix[0][0] = 9

    assert matrix == [[9, 0], [0, 0]]


def test_random_matrix_has_the_requested_size_and_interval():
    matrix = run_solutions(LESSON, last_exercise=2)['matriz_aleatoria'](50, 20, 1)

    assert len(matrix) == 50
    assert all(len(row) == 20 for row in matrix)
    assert {number for row in matrix for number in row} == {-1, 0, 1}
