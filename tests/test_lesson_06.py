"""Expected results of the exercises in lesson 6, while loops."""

import pytest
from notebooks import ROOT, run_cell, solutions

SOLUTIONS = solutions(ROOT / 'lessons' / '06-while-loops.ipynb')

TIMES_TABLE_OF_2 = [
    '2 x 1 = 2',
    '2 x 2 = 4',
    '2 x 3 = 6',
    '2 x 4 = 8',
    '2 x 5 = 10',
    '2 x 6 = 12',
    '2 x 7 = 14',
    '2 x 8 = 16',
    '2 x 9 = 18',
    '2 x 10 = 20',
]


@pytest.mark.parametrize(
    ('exercise', 'inputs', 'expected'),
    [
        (1, [7], ['1', '3', '5', '7']),
        (1, [8], ['1', '3', '5', '7']),
        (1, [2], ['1']),
        (1, [1], ['O número precisa ser maior do que 1.']),
        (2, [], [str(number) for number in range(20, -1, -1)]),
        (3, [2], TIMES_TABLE_OF_2),
        (4, [1, 10], ['Somatório de 1 até 10: 55']),
        (4, [-2, 3], ['Somatório de -2 até 3: 3']),
        (4, [3, 3], ['Somatório de 3 até 3: 3']),
        (4, [5, 1], ['O limite inferior precisa ser menor ou igual ao superior.']),
        (5, [3, 4], ['3', '6', '9', '12']),
        (6, [5], ['Produtório: 120 (par)']),
        (6, [2], ['Produtório: 2 (par)']),
        (6, [1], ['Produtório: 1 (ímpar)']),
        (6, [0], ['O valor precisa ser maior do que 0.']),
        (7, [2, 4, 7, 0], ['Quantidade: 3', 'Somatório: 13', 'Média: 4.33']),
        (7, [5, 0], ['Quantidade: 1', 'Somatório: 5', 'Média: 5.00']),
        (7, [0], ['Quantidade: 0', 'Somatório: 0']),
        (8, [1], ['1000 números de 1 a 1000 são divisíveis por 1.']),
        (8, [7], ['142 números de 1 a 1000 são divisíveis por 7.']),
        (8, [9], ['111 números de 1 a 1000 são divisíveis por 9.']),
        (8, [0], []),
        (9, [11], ['A A A B B B C C C A A', 'A: 5, B: 3, C: 3']),
        (9, [4], ['A A A B', 'A: 3, B: 1, C: 0']),
        (9, [1], ['A', 'A: 1, B: 0, C: 0']),
    ],
)
def test_solution_shows_the_expected_result(exercise, inputs, expected):
    output = run_cell(SOLUTIONS[exercise], inputs=inputs)

    # The first lines are the prompts, one for each input
    results = output.splitlines()[len(inputs) :]
    assert [line.rstrip() for line in results] == expected


def test_exercise_8_asks_again_until_the_value_is_valid():
    output = run_cell(SOLUTIONS[8], inputs=[10, -1, 3])

    assert output.splitlines() == [
        'Digite um valor de 1 a 9 (0 para sair): 10',
        'Valor fora do intervalo de 1 a 9.',
        'Digite um valor de 1 a 9 (0 para sair): -1',
        'Valor fora do intervalo de 1 a 9.',
        'Digite um valor de 1 a 9 (0 para sair): 3',
        '333 números de 1 a 1000 são divisíveis por 3.',
    ]
