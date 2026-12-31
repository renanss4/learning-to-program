"""Expected results of the exercises in lesson 8, functions."""

import math

import pytest
from notebooks import ROOT, run_solutions

LESSON = ROOT / 'lessons' / '08-functions.ipynb'


@pytest.mark.parametrize(
    ('exercise', 'function', 'arguments', 'expected'),
    [
        (1, 'no_intervalo', [1, 10, 5], True),
        (1, 'no_intervalo', [1, 10, 1], True),
        (1, 'no_intervalo', [1, 10, 10], True),
        (1, 'no_intervalo', [1, 10, 0], False),
        (1, 'no_intervalo', [1, 10, 11], False),
        (2, 'no_intervalo', [1, 10, 1], True),
        (2, 'no_intervalo', [1, 10, 10], True),
        (2, 'no_intervalo', [1, 10, 11], False),
        (2, 'no_intervalo', [1, 10, 5, False], True),
        (2, 'no_intervalo', [1, 10, 1, False], False),
        (2, 'no_intervalo', [1, 10, 10, False], False),
        (3, 'nota_valida', [0], True),
        (3, 'nota_valida', [10], True),
        (3, 'nota_valida', [-0.1], False),
        (3, 'nota_valida', [10.1], False),
        (4, 'fatorial', [0], 1),
        (4, 'fatorial', [1], 1),
        (4, 'fatorial', [2], 2),
        (4, 'fatorial', [5], 120),
        (5, 'calcular_s', [5, 2], 10),
        (5, 'calcular_s', [10, 3], 120),
        (5, 'calcular_s', [4, 0], 1),
        (5, 'calcular_s', [4, 4], 1),
        (6, 'aproximar_e', [-1], None),
        (6, 'aproximar_e', [0], None),
        (6, 'aproximar_e', [1], 1),
        (6, 'aproximar_e', [3], 2.5),
        (6, 'aproximar_e', [15], pytest.approx(math.e)),
        (7, 'aproximar_cosseno', [0, 0.5], None),
        (7, 'aproximar_cosseno', [1, 0.5], 1),
        (7, 'aproximar_cosseno', [2, 1], 0.5),
        (7, 'aproximar_cosseno', [10, 0.5], pytest.approx(math.cos(0.5))),
        (8, 'aproximar_seno', [0, 0.5], None),
        (8, 'aproximar_seno', [1, 0.5], 0.5),
        (8, 'aproximar_seno', [2, 1], pytest.approx(5 / 6)),
        (8, 'aproximar_seno', [10, 0.5], pytest.approx(math.sin(0.5))),
    ],
)
def test_function_returns_the_expected_value(exercise, function, arguments, expected):
    names = run_solutions(LESSON, last_exercise=exercise)

    assert names[function](*arguments) == expected
