"""Expected results of the exercises in lesson 9, using lists."""

import pytest
from notebooks import ROOT, run_solutions

LESSON = ROOT / 'lessons' / '09-using-lists.ipynb'


@pytest.mark.parametrize(
    ('exercise', 'function', 'arguments', 'expected'),
    [
        (1, 'maior_elemento', [[3, 9, 2, 7]], 9),
        (1, 'maior_elemento', [[-5, -2, -8]], -2),
        (1, 'maior_elemento', [[4]], 4),
        (2, 'eh_primo', [1], False),
        (2, 'eh_primo', [2], True),
        (2, 'eh_primo', [4], False),
        (2, 'eh_primo', [9], False),
        (2, 'eh_primo', [13], True),
        (2, 'eh_primo', [15], False),
        (2, 'contar_primos', [[2, 3, 4, 5, 8, 11, 15]], 4),
        (2, 'contar_primos', [[]], 0),
        (4, 'soma_pares', [[1, 2, 3, 4, 5, 6]], 12),
        (4, 'soma_pares', [[1, 3]], 0),
        (5, 'contem', [[1, 2, 3], 3], True),
        (5, 'contem', [[1, 2, 3], 7], False),
        (6, 'primeira_soma_maior', [[10, 20], [5, 5, 5]], True),
        (6, 'primeira_soma_maior', [[5], [10, 20]], False),
        (6, 'primeira_soma_maior', [[5, 5], [10]], False),
        (8, 'media_e_moda', [[7.5, 8.0, 7.5, 9.0]], [8.0, 7.5]),
        (8, 'media_e_moda', [[0, 10, 10, 0, 10]], [6, 10]),
        (8, 'media_e_moda', [[7.5, 10.1]], None),
        (8, 'media_e_moda', [[7.5, -0.1]], None),
        (9, 'contar_acertos', [list('AACEDBCEBD')], 10),
        (9, 'contar_acertos', [list('ABCEDBAEBC')], 7),
        (9, 'contar_acertos', [list('BBBBBCBBCB')], 0),
        (10, 'eh_palindromo', ['radar'], True),
        (10, 'eh_palindromo', ['abba'], True),
        (10, 'eh_palindromo', ['ab'], False),
        (10, 'eh_palindromo', ['abca'], False),
        (10, 'eh_palindromo', ['Radar'], False),
        (10, 'eh_palindromo', ['a base do teto desaba'], False),
        (11, 'contar_caracteres', ['Python 3 é legal!'], [3, 8, 1]),
        (11, 'contar_caracteres', ['AZ az 09'], [2, 2, 2]),
        (11, 'contar_caracteres', [''], [0, 0, 0]),
    ],
)
def test_function_returns_the_expected_value(exercise, function, arguments, expected):
    names = run_solutions(LESSON, last_exercise=exercise)

    assert names[function](*arguments) == expected


@pytest.mark.parametrize(
    ('exercise', 'function', 'argument', 'expected'),
    [
        (3, 'mostrar_invertida', [1, 'abc', 3.14, True], ['True', '3.14', 'abc', '1']),
        (3, 'mostrar_invertida', [], []),
        (7, 'mostrar_fatoriais', [0, 3, 5], ['0! = 1', '3! = 6', '5! = 120']),
    ],
)
def test_function_prints_the_expected_lines(exercise, function, argument, expected, capsys):
    names = run_solutions(LESSON, last_exercise=exercise)

    names[function](argument)

    assert capsys.readouterr().out.splitlines() == expected
