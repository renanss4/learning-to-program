"""Expected results of the exercises in lesson 10, creating lists."""

from copy import deepcopy

import pytest
from notebooks import ROOT, run_solutions

LESSON = ROOT / 'lessons' / '10-creating-lists.ipynb'


@pytest.mark.parametrize(
    ('exercise', 'function', 'arguments', 'expected'),
    [
        (2, 'modulos', [[-5, 10, -15, 0]], [5, 10, 15, 0]),
        (2, 'modulos', [[0.5, -0.5]], [0.5, 0.5]),
        (2, 'modulos', [[]], []),
        (3, 'dividir_pelo_maior', [[2, 4, 8, 10]], [0.2, 0.4, 0.8, 1]),
        (3, 'dividir_pelo_maior', [[-4, -2]], [2, 1]),
        (4, 'filtrar_primos', [[0, 1, 2, 3, 5, 6, 29, 30]], [2, 3, 5, 29]),
        (4, 'filtrar_primos', [[-7, 4, 9, 15, 25]], []),
        (5, 'proximo_primo', [1], 2),
        (5, 'proximo_primo', [7], 11),
        (5, 'proximo_primo', [10], 11),
        (5, 'primos_a_partir_de', [5, 10], [11, 13, 17, 19, 23]),
        (5, 'primos_a_partir_de', [3, 7], [7, 11, 13]),
        (5, 'primos_a_partir_de', [2, 8], [11, 13]),
        (5, 'primos_a_partir_de', [0, 7], []),
        (6, 'multiplicar_listas', [[1, 2, 3, 4], [10, 10]], [10, 20, 3, 4]),
        (6, 'multiplicar_listas', [[10, 10], [1, 2, 3, 4]], [10, 20, 3, 4]),
        (6, 'multiplicar_listas', [[2, 3], [4, 5]], [8, 15]),
        (6, 'multiplicar_listas', [[], []], []),
        (7, 'trocar_extremos', [[1, 2, 3, 4, 5, 6]], [6, 5, 4, 3, 2, 1]),
        (7, 'trocar_extremos', [[1, 2]], [2, 1]),
        (7, 'trocar_extremos', [[1, 2, 3]], None),
        (7, 'trocar_extremos', [[]], None),
        (8, 'elementos_em_comum', [[1, 2, 3, 4, 5, 3], [3, 4, 5, 6, 7]], [3, 4, 5]),
        (8, 'elementos_em_comum', [[1, 2], [3]], []),
    ],
)
def test_function_returns_a_new_value(exercise, function, arguments, expected):
    names = run_solutions(LESSON, last_exercise=exercise)
    original_arguments = deepcopy(arguments)

    assert names[function](*arguments) == expected
    assert arguments == original_arguments


@pytest.mark.parametrize(('exercise', 'quantity'), [(1, 0), (1, 1), (1, 1000)])
def test_random_numbers_have_the_requested_quantity(exercise, quantity):
    names = run_solutions(LESSON, last_exercise=exercise)

    numbers = names['numeros_aleatorios'](quantity)

    assert len(numbers) == quantity
    assert all(isinstance(number, int) for number in numbers)


def test_random_numbers_are_not_all_the_same():
    names = run_solutions(LESSON, last_exercise=1)

    assert len(set(names['numeros_aleatorios'](1000))) > 1
