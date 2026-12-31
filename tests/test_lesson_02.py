"""Expected results of the exercises in lesson 2, variables, input and output."""

from datetime import date

import pytest
from notebooks import ROOT, run_cell, solutions

SOLUTIONS = solutions(ROOT / 'lessons' / '02-variables-input-output.ipynb')


@pytest.mark.parametrize(
    ('exercise', 'inputs', 'expected'),
    [
        (1, [3, 4], 'A hipotenusa é: 5.0'),
        (2, [5.5, 4], 'A área do triângulo é: 11.0'),
        (3, [8, 3, 4], 'A área do trapézio é: 22.0'),
        (4, [3, 2], "f'(x) = 12.0"),
        (5, [1.5], '1500mm'),
        (7, [2, 4, 40, 20], 'Total em segundos: 189620s'),
        (7, [0, 1, 0, 20], 'Total em segundos: 3620s'),
        (9, [80, 25], 'Preço a pagar: R$60.00'),
        (10, [150, 60], 'Tempo de viagem: 2.5 horas'),
        (11, [100], '100.0°C = 212.0°F'),
        (12, [100, 2], 'Preço a pagar: R$135.00'),
        (13, [10, 1], 'Você já perdeu aproximadamente 25.3 dias de vida.'),
    ],
)
def test_solution_shows_the_expected_result(exercise, inputs, expected):
    output = run_cell(SOLUTIONS[exercise], inputs=inputs)

    assert output.splitlines()[-1] == expected


def test_exercise_6_uses_the_current_year():
    output = run_cell(SOLUTIONS[6], inputs=['Fulano Beltrano', date.today().year - 22])

    assert output.splitlines()[-1] == 'Fulano Beltrano, você tem 22 anos de idade.'


def test_exercise_8_follows_the_dialog_of_the_statement():
    output = run_cell(SOLUTIONS[8], inputs=[7450.75, 13])

    assert output.splitlines() == [
        'Qual o valor do salário atual? R$ 7450.75',
        'Qual o percentual de aumento? 13',
        'O valor do aumento é de R$968.60',
        'O salário com aumento de 13.0% é de R$8419.35',
    ]
