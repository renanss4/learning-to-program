"""Expected results of the exercises in lesson 5, conditionals with elif."""

import pytest
from notebooks import ROOT, run_cell, solutions

SOLUTIONS = solutions(ROOT / 'lessons' / '05-conditionals-elif.ipynb')

ANGLES_TOO_BIG = 'A soma dos ângulos ultrapassa 180°.'
NO_DISCOUNT = 'O cliente não tem direito a desconto.'
NEGATIVE_SIDE = 'Os lados não podem ser negativos.'
NOT_A_TRIANGLE = 'Essas medidas não formam um triângulo.'
UNKNOWN_STATE = 'Os valores informados não constam no banco de dados.'


@pytest.mark.parametrize(
    ('exercise', 'inputs', 'expected'),
    [
        (1, [60, 60, 60], 'Triângulo acutângulo'),
        (1, [90, 45, 45], 'Triângulo retângulo'),
        (1, [45, 90, 45], 'Triângulo retângulo'),
        (1, [45, 45, 90], 'Triângulo retângulo'),
        (1, [91, 45, 44], 'Triângulo obtusângulo'),
        (1, [45, 91, 44], 'Triângulo obtusângulo'),
        (1, [45, 44, 91], 'Triângulo obtusângulo'),
        (1, [90, 45, 46], ANGLES_TOO_BIG),
        (2, [1, 5, 9], 'Maior: 9.0, menor: 1.0'),
        (2, [1, 9, 5], 'Maior: 9.0, menor: 1.0'),
        (2, [5, 1, 9], 'Maior: 9.0, menor: 1.0'),
        (2, [5, 9, 1], 'Maior: 9.0, menor: 1.0'),
        (2, [9, 1, 5], 'Maior: 9.0, menor: 1.0'),
        (2, [9, 5, 1], 'Maior: 9.0, menor: 1.0'),
        (3, ['seguidor', 200], 'Desconto de 5%. Valor final: R$190.00'),
        (3, ['comentarista', 200], 'Desconto de 8%. Valor final: R$184.00'),
        (3, ['fã', 200], 'Desconto de 12%. Valor final: R$176.00'),
        (3, ['seguidor', 101], 'Desconto de 5%. Valor final: R$95.95'),
        (3, ['seguidor', 100], NO_DISCOUNT),
        (3, ['visitante', 200], NO_DISCOUNT),
        (4, ['Celsius', 100], '212.0°F e 373.0K'),
        (4, ['Fahrenheit', 212], '100.0°C e 373.0K'),
        (4, ['Kelvin', 373], '100.0°C e 212.0°F'),
        (4, ['Rankine', 100], 'Unidade inválida.'),
        (5, [3, 3, 3], 'Triângulo equilátero'),
        (5, [3, 3, 5], 'Triângulo isósceles'),
        (5, [3, 5, 3], 'Triângulo isósceles'),
        (5, [5, 3, 3], 'Triângulo isósceles'),
        (5, [3, 4, 5], 'Triângulo escaleno'),
        (5, [1, 2, 3], NOT_A_TRIANGLE),
        (5, [3, 1, 2], NOT_A_TRIANGLE),
        (5, [2, 3, 1], NOT_A_TRIANGLE),
        (5, [0, 3, 3], NOT_A_TRIANGLE),
        (5, [3, 0, 3], NOT_A_TRIANGLE),
        (5, [3, 3, 0], NOT_A_TRIANGLE),
        (5, [-3, 4, 5], NEGATIVE_SIDE),
        (5, [3, -4, 5], NEGATIVE_SIDE),
        (5, [3, 4, -5], NEGATIVE_SIDE),
        (6, [100, -1], 'Sólido'),
        (6, [100, 0], 'Mistura sólido-líquido'),
        (6, [100, 0.5], 'Líquido'),
        (6, [100, 99.5], 'Líquido'),
        (6, [100, 100], 'Mistura líquido-vapor'),
        (6, [100, 100.5], 'Gasoso'),
        (6, [200, 119], UNKNOWN_STATE),
        (6, [200, 120], 'Mistura líquido-vapor'),
        (6, [200, 121], 'Gasoso'),
        (6, [300, 133.6], 'Mistura líquido-vapor'),
        (6, [400, 143.6], 'Mistura líquido-vapor'),
        (6, [500, 151.9], 'Mistura líquido-vapor'),
        (6, [250, 200], UNKNOWN_STATE),
    ],
)
def test_solution_shows_the_expected_result(exercise, inputs, expected):
    output = run_cell(SOLUTIONS[exercise], inputs=inputs)

    # The first lines are the prompts, one for each input
    assert output.splitlines()[len(inputs) :] == [expected]
