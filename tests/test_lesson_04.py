"""Expected results of the exercises in lesson 4, conditionals with if and else."""

import pytest
from notebooks import ROOT, run_cell, solutions

SOLUTIONS = solutions(ROOT / 'lessons' / '04-conditionals-if-else.ipynb')

FIT = 'Candidato apto para o curso.'
UNFIT = 'Candidato não apto para o curso.'
TRIANGLE = 'Existe um triângulo com essas medidas.'
NOT_A_TRIANGLE = 'Não existe um triângulo com essas medidas.'
NEGATIVE_SIDE = 'Os lados não podem ser negativos.'
UNAVAILABLE = 'Valor indisponível, dirija-se a outro caixa.'


@pytest.mark.parametrize(
    ('exercise', 'inputs', 'expected'),
    [
        (1, [3, 4], ['A hipotenusa é: 5.0']),
        (1, [0, 4], ['A hipotenusa é: 4.0']),
        (1, [4, 0], ['A hipotenusa é: 4.0']),
        (1, [-3, 4], ['Os catetos não podem ser negativos.']),
        (1, [3, -4], ['Os catetos não podem ser negativos.']),
        (2, [5, 9], ['O maior valor é o 9']),
        (2, [5, -1], ['O maior valor é o 5']),
        (3, [0.5], ['0.5 está no intervalo 0 < x < 1']),
        (3, [0], ['0.0 não está no intervalo 0 < x < 1']),
        (3, [1], ['1.0 não está no intervalo 0 < x < 1']),
        (4, ['a'], ['a é uma vogal']),
        (4, ['e'], ['e é uma vogal']),
        (4, ['i'], ['i é uma vogal']),
        (4, ['o'], ['o é uma vogal']),
        (4, ['U'], ['u é uma vogal']),
        (4, ['b'], ['b não é uma vogal']),
        (5, [15, 5], ['15 é múltiplo de 5']),
        (5, [5, 15], ['5 não é múltiplo de 15']),
        (5, [10, 0], ['O segundo valor não pode ser zero.']),
        (6, [10000], ['Desconto de 15%: R$1500.00', 'Valor final: R$8500.00']),
        (6, [6999], ['Desconto de 15%: R$1049.85', 'Valor final: R$5949.15']),
        (6, [100], ['Desconto de 5%: R$5.00', 'Valor final: R$95.00']),
        (7, [5, 9], ['O maior valor é o 9.0']),
        (7, [9, 5], ['O maior valor é o 9.0']),
        (7, [5, 5], ['Os valores são iguais.']),
        (8, [185], ['Cédulas de R$50: 3', 'Cédulas de R$10: 3', 'Cédulas de R$5: 1']),
        (8, [50], ['Cédulas de R$50: 1', 'Cédulas de R$10: 0', 'Cédulas de R$5: 0']),
        (8, [10], ['Cédulas de R$50: 0', 'Cédulas de R$10: 1', 'Cédulas de R$5: 0']),
        (8, [5], ['Cédulas de R$50: 0', 'Cédulas de R$10: 0', 'Cédulas de R$5: 1']),
        (8, [52], [UNAVAILABLE]),
        (8, [0], [UNAVAILABLE]),
        (8, [-50], [UNAVAILABLE]),
        (9, [3, 4, 5], [TRIANGLE]),
        (9, [1, 2, 3], [NOT_A_TRIANGLE]),
        (9, [3, 1, 2], [NOT_A_TRIANGLE]),
        (9, [2, 3, 1], [NOT_A_TRIANGLE]),
        (9, [0, 3, 3], [NOT_A_TRIANGLE]),
        (9, [3, 0, 3], [NOT_A_TRIANGLE]),
        (9, [3, 3, 0], [NOT_A_TRIANGLE]),
        (9, [-3, 4, 5], [NEGATIVE_SIDE]),
        (9, [3, -4, 5], [NEGATIVE_SIDE]),
        (9, [3, 4, -5], [NEGATIVE_SIDE]),
        (10, [1.75, 22, 1601, 65], [FIT]),
        (10, [1.80, 40, 2000, 95], [FIT]),
        (10, [1.74, 30, 2000, 80], [UNFIT]),
        (10, [1.80, 21, 2000, 80], [UNFIT]),
        (10, [1.80, 41, 2000, 80], [UNFIT]),
        (10, [1.80, 30, 1600, 80], [UNFIT]),
        (10, [1.80, 30, 2000, 64], [UNFIT]),
        (10, [1.80, 30, 2000, 96], [UNFIT]),
    ],
)
def test_solution_shows_the_expected_result(exercise, inputs, expected):
    output = run_cell(SOLUTIONS[exercise], inputs=inputs)

    # The first lines are the prompts, one for each input
    assert output.splitlines()[len(inputs) :] == expected
