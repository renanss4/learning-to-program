"""Expected results of the exercises in lesson 14, dictionaries."""

import pytest
from notebooks import ROOT, run_cell, run_solutions, solutions

LESSON = ROOT / 'lessons' / '14-dictionaries.ipynb'

SOUTH = {
    'Paraná': ['PR', 'Curitiba'],
    'Rio Grande do Sul': ['RS', 'Porto Alegre'],
    'Santa Catarina': ['SC', 'Florianópolis'],
}


def test_the_dictionaries_describe_the_same_27_states():
    data = run_solutions(LESSON, last_exercise=1)
    codes_in_regions = [code for codes in data['regioes'].values() for code in codes]

    assert len(data['siglas']) == 27
    assert sorted(codes_in_regions) == sorted(data['siglas'])
    assert set(data['siglas'].values()) == set(data['capitais']) == set(data['populacoes'])


@pytest.mark.parametrize(
    ('exercise', 'function', 'argument', 'expected'),
    [
        (1, 'capital_v1', 'Santa Catarina', 'Florianópolis'),
        (1, 'capital_v1', 'Texas', 'indisponível'),
        (1, 'capital_v2', 'Amapá', 'Macapá'),
        (1, 'capital_v2', 'Texas', 'indisponível'),
        (3, 'estados_da_regiao', 'Sul', ['Paraná', 'Rio Grande do Sul', 'Santa Catarina']),
        (3, 'estados_da_regiao', 'Atlântida', None),
        (4, 'capitais_da_regiao', 'Sul', ['Curitiba', 'Porto Alegre', 'Florianópolis']),
        (4, 'capitais_da_regiao', 'Atlântida', None),
        (5, 'dados_da_regiao', 'Sul', SOUTH),
        (5, 'dados_da_regiao', 'Atlântida', None),
    ],
)
def test_function_returns_the_expected_value(exercise, function, argument, expected):
    names = run_solutions(LESSON, last_exercise=exercise)

    assert names[function](argument) == expected


def test_exercise_2_shows_every_state(capsys):
    names = run_solutions(LESSON, last_exercise=2)

    names['mostrar_estados']()

    lines = capsys.readouterr().out.splitlines()
    assert len(lines) == 27
    assert lines[:2] == ['Estado: Acre (AC)', 'Estado: Alagoas (AL)']


def test_exercise_6_organizes_the_data_by_region_and_by_state():
    names = run_solutions(LESSON, last_exercise=6)

    assert names['populacao_regiao'] == {
        'Norte': 17.29,
        'Nordeste': 55.9,
        'Centro-Oeste': 15.3,
        'Sudeste': 83.8,
        'Sul': 29.1,
    }
    assert names['estados_por_regiao']['Sul'] == {
        'Paraná': 11.1,
        'Rio Grande do Sul': 11.2,
        'Santa Catarina': 6.8,
    }
    assert names['ficha_estado']['Santa Catarina'] == {
        'sigla': 'SC',
        'regiao': 'Sul',
        'capital': 'Florianópolis',
        'populacao': 6.8,
    }


def test_exercise_6_shows_the_smallest_populations_in_both_ways():
    names = run_solutions(LESSON, last_exercise=5)

    lines = run_cell(solutions(LESSON)[6], names).splitlines()

    assert lines[-2:] == ['d) Roraima Amapá Acre', 'e) Roraima Amapá Acre']


@pytest.mark.parametrize('numbers', [[], [1], [3, 1, 2], [2, 3, 2, 1, 5, 4]])
def test_exercise_6_sorts_a_list_by_hand(numbers):
    names = run_solutions(LESSON, last_exercise=6)
    expected = sorted(numbers)

    names['ordenar'](numbers)

    assert numbers == expected
