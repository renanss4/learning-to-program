"""Expected results of exam 2 from 2022/1."""

import pytest
from notebooks import ROOT, run_solutions

EXAM = ROOT / 'exams' / 'exam-2-2022-1.ipynb'


@pytest.mark.parametrize(
    ('size', 'expected'),
    [
        (2, [' **', '** ']),
        (5, ['    *****', '   ***** ', '  *****  ', ' *****   ', '*****    ']),
    ],
)
def test_question_1_returns_the_figure_as_a_matrix(size, expected):
    matrix = run_solutions(EXAM, last_exercise=1)['figura'](size)

    assert matrix == [list(line) for line in expected]


@pytest.mark.parametrize(
    ('matrix', 'expected'),
    [
        ([[1, 1, -4], [2, -1, -2], [3, -2, 1]], [1]),
        ([[1, 1, 4], [2, 1, 2], [3, 1, 1]], []),
        ([[1, 2, 3, 4], [-1, 3, 4, 5], [1, 2, 5, 7], [0, 5, 7, -1]], [1, 2]),
        ([[1, 2, 3, 4], [-1, 3, 4, 5], [1, 2, 6, 7], [0, 5, 7, -1]], [2]),
        ([[8, -3, 1], [4, -4, 2]], []),
        ([[1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 1]], []),
    ],
)
def test_question_2_finds_the_diagonals_with_equal_values(matrix, expected):
    names = run_solutions(EXAM, last_exercise=2)

    assert names['diagonais_iguais_abaixo_secundaria'](matrix) == expected


def test_question_3_1_describes_the_player():
    player_class = run_solutions(EXAM, last_exercise='3.1')['PlayerCS']

    assert str(player_class(123, 87, armaFavorita='sniper')) == (
        'player id: 123, créditos: 87, jogo: CS, '
        'time favorito: contra-terrorista, arma favorita: sniper'
    )
    assert str(player_class()) == (
        'player id: 0, créditos: 0, jogo: CS, '
        'time favorito: contra-terrorista, arma favorita: rifle'
    )


def test_question_3_2_does_not_accept_a_repeated_player():
    names = run_solutions(EXAM, last_exercise='3.2')
    registry = names['CadastroPlayers']()

    assert registry.adicionaPlayer(names['Player'](1, 50)) is True
    assert registry.adicionaPlayer(names['PlayerCS'](2, 87)) is True
    assert registry.adicionaPlayer(names['PlayerCS'](1, 10)) is False
