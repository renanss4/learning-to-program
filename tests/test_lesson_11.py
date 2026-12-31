"""Expected results of the exercises in lesson 11, using matrices."""

import pytest
from notebooks import ROOT, run_solutions

LESSON = ROOT / 'lessons' / '11-using-matrices.ipynb'

NO_SADDLE_POINT = 'A matriz não possui ponto de sela.'


@pytest.mark.parametrize(
    ('exercise', 'function', 'arguments', 'expected'),
    [
        (1, 'soma_matriz', [[[1, 2, 3], [4, 5, 6]]], 21),
        (3, 'maior_texto', [[['sol', 'lua'], ['estrela', 'mar']]], 'estrela'),
        (3, 'maior_texto', [[['abacaxi', 'uva']]], 'abacaxi'),
        (3, 'maior_texto', [[['a']]], 'a'),
        (4, 'menor_elemento', [[[100, 22, 32], [212, 15, 1], [35, 24, 21]]], [1, 1, 2]),
        (4, 'menor_elemento', [[[0, 2], [1, 4]]], [0, 0, 0]),
        (4, 'menor_elemento', [[[2, 1], [3, 4]]], [1, 0, 1]),
        (4, 'menor_elemento', [[[3, 2], [1, 4]]], [1, 1, 0]),
        (4, 'menor_elemento', [[[5]]], [5, 0, 0]),
        (5, 'contar_primos_matriz', [[[1, 2, 3], [4, 5, 6], [7, 8, 9]]], 4),
        (5, 'contar_primos_matriz', [[[4, 9], [15, 25]]], 0),
        (6, 'matriz_contem', [[[1, 2], [3, 4]], 4], True),
        (6, 'matriz_contem', [[[1, 2], [3, 4]], 9], False),
        (7, 'eh_quadrada', [[[1, 2], [3, 4]]], True),
        (7, 'eh_quadrada', [[[1, 2, 3], [4, 5, 6]]], False),
        (7, 'eh_quadrada', [[[1, 2], [3, 4], [5, 6]]], False),
        (7, 'eh_quadrada', [[[1, 2], [3]]], False),
        (8, 'soma_colunas', [[[1, 2, 3], [4, 5, 6], [7, 8, 9]]], [12, 15, 18]),
        (8, 'soma_colunas', [[[1, 2, 3], [4, 5, 6]]], None),
        (11, 'eh_simetrica', [[[1, 2, 4], [2, 5, 6], [4, 6, 9]]], True),
        (11, 'eh_simetrica', [[[1, 2, 4], [3, 5, 6], [4, 6, 9]]], False),
        (11, 'eh_simetrica', [[[1, 2, 4], [2, 5, 6], [4, 7, 9]]], False),
        (11, 'eh_simetrica', [[[1, 0, 0, 0], [0, 1, 0, 5], [0, 0, 1, 0], [0, 6, 0, 1]]], False),
        (12, 'minmax', [[[5, 8, 3], [9, 1, 7], [4, 6, 2]]], [1, 0, 9]),
        (12, 'minmax', [[[0, 3, 5], [6, 7, 8]]], [0, 2, 5]),
        (12, 'minmax', [[[5, 8, 3], [9, 4, 7], [1, 6, 2]]], [2, 1, 6]),
        (12, 'minmax', [[[3], [1]]], [1, 0, 1]),
        (14, 'elementos_unicos', [[[1, 2, 2], [3, 1, 1]]], [1, 2, 3]),
    ],
)
def test_function_returns_the_expected_value(exercise, function, arguments, expected):
    names = run_solutions(LESSON, last_exercise=exercise)

    assert names[function](*arguments) == expected


@pytest.mark.parametrize(
    ('exercise', 'function', 'matrix', 'expected'),
    [
        (2, 'mostrar_matriz', [[1, 2, 3], [4, 5, 6]], ['1 2 3', '4 5 6']),
        (
            9,
            'mostrar_vazios',
            [['a', '', 'b'], ['', 'c', ''], ['e', 'f', 'g']],
            ['Linhas com valores vazios: [0, 1]', 'Colunas com valores vazios: [1, 0, 2]'],
        ),
        (
            9,
            'mostrar_vazios',
            [['a', 'b']],
            ['Linhas com valores vazios: []', 'Colunas com valores vazios: []'],
        ),
        (
            10,
            'mostrar_negativos',
            [[1, -2, 4], [3, -5, 6], [-8, -7, -9]],
            [
                'A linha 2 tem somente valores negativos',
                'A coluna 1 tem somente valores negativos',
            ],
        ),
        (
            10,
            'mostrar_negativos',
            [[-1, -2], [-3, -4]],
            [
                'A linha 0 tem somente valores negativos',
                'A linha 1 tem somente valores negativos',
                'A coluna 0 tem somente valores negativos',
                'A coluna 1 tem somente valores negativos',
            ],
        ),
        (10, 'mostrar_negativos', [[1, -1], [-1, 2]], []),
        (10, 'mostrar_negativos', [[0, -1]], ['A coluna 1 tem somente valores negativos']),
        (
            13,
            'ponto_de_sela',
            [[3, 8, 5], [1, 0, 6], [2, 4, 9]],
            ['Ponto de sela: 3 na linha 0, coluna 0'],
        ),
        (13, 'ponto_de_sela', [[1, 2], [4, 3]], ['Ponto de sela: 3 na linha 1, coluna 1']),
        (13, 'ponto_de_sela', [[1, 2], [2, 1]], [NO_SADDLE_POINT]),
        (
            15,
            'mostrar_repeticoes',
            [[1, 2, 2], [3, 1, 1]],
            ['1 aparece 3 vez(es)', '2 aparece 2 vez(es)', '3 aparece 1 vez(es)'],
        ),
    ],
)
def test_function_prints_the_expected_lines(exercise, function, matrix, expected, capsys):
    names = run_solutions(LESSON, last_exercise=exercise)

    names[function](matrix)

    lines = capsys.readouterr().out.splitlines()
    assert [line.rstrip() for line in lines] == expected
