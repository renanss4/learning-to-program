"""Expected behavior of the classes in lesson 15, object-oriented programming."""

import pytest
from notebooks import ROOT, run_solutions

LESSON = ROOT / 'lessons' / '15-object-oriented-programming.ipynb'


def test_account_deposits_and_withdraws():
    account = run_solutions(LESSON, last_exercise=1)['ContaBancaria']('Ana', '1234')

    assert account.obter_saldo() == 0
    assert account.depositar(100) is True
    assert account.sacar(30) is True
    assert account.obter_saldo() == 70
    assert account.sacar(70) is True
    assert account.obter_saldo() == 0
    assert account.depositar(1) is True
    assert account.sacar(1) is True


def test_account_refuses_invalid_values():
    account = run_solutions(LESSON, last_exercise=1)['ContaBancaria']('Ana', '1234', 100)

    assert account.sacar(101) is False
    assert account.sacar(0) is False
    assert account.sacar(-10) is False
    assert account.depositar(0) is False
    assert account.depositar(-10) is False
    assert account.obter_saldo() == 100


def test_account_tells_if_the_balance_is_negative():
    account_class = run_solutions(LESSON, last_exercise=1)['ContaBancaria']

    assert account_class('Ana', '1234', -1).esta_negativo() is True
    assert account_class('Ana', '1234', 0).esta_negativo() is False


def test_account_changes_the_password_only_with_the_current_one():
    account = run_solutions(LESSON, last_exercise=1)['ContaBancaria']('Ana', '1234')

    assert account.trocar_senha('wrong', '0000') is False
    assert account.trocar_senha('1234', '0000') is True
    assert account.trocar_senha('1234', '9999') is False


def test_car_tank_has_a_limit():
    car = run_solutions(LESSON, last_exercise=2)['Carro'](50, 10)

    assert car.informar_gasolina() == 0
    assert car.abastecer(51) is False
    assert car.abastecer(0) is False
    assert car.abastecer(-1) is False
    assert car.informar_gasolina() == 0
    assert car.abastecer(1) is True
    assert car.abastecer(49) is True
    assert car.informar_gasolina() == 50


def test_car_uses_gas_until_the_tank_is_empty():
    car = run_solutions(LESSON, last_exercise=2)['Carro'](50, 10, 30)

    assert car.consumir_gasolina(100) is True
    assert car.informar_gasolina() == 20
    assert car.consumir_gasolina(200) is True
    assert car.informar_gasolina() == 0
    assert car.consumir_gasolina(1) is False
    assert car.informar_gasolina() == 0


def test_car_does_not_accept_a_negative_distance():
    car = run_solutions(LESSON, last_exercise=2)['Carro'](50, 10, 5)

    assert car.consumir_gasolina(-400) is False
    assert car.informar_gasolina() == 5
    assert car.consumir_gasolina(0) is True


@pytest.mark.parametrize(('gas', 'expected'), [(4.9, True), (5, False), (5.1, False)])
def test_car_reserve_is_below_10_percent_of_the_tank(gas, expected):
    car = run_solutions(LESSON, last_exercise=2)['Carro'](50, 10, gas)

    assert car.esta_na_reserva() is expected


def test_person_has_default_values_and_a_valid_age():
    person = run_solutions(LESSON, last_exercise=3)['Pessoa']()

    assert [person.obter_nome(), person.obter_rg(), person.obter_idade()] == ['Sem nome', '', 0]
    person.atualizar_idade(1)
    assert person.obter_idade() == 1
    person.atualizar_idade(0)
    person.atualizar_idade(-5)
    assert person.obter_idade() == 1


def test_registry_manages_people_by_their_id(capsys):
    names = run_solutions(LESSON, last_exercise=3)
    registry = names['CadastroPessoas']()
    person = names['Pessoa']

    assert registry.mais_velha() is None
    assert registry.adicionar(person('Ana', '111', 30)) is True
    assert registry.adicionar(person('Bruno', '222', 45)) is True
    assert registry.adicionar(person('Carla', '333', 20)) is True
    assert registry.adicionar(person('Outra Ana', '111', 90)) is False

    assert registry.consultar('111') == ['Ana', 30]
    assert registry.consultar('999') is None
    assert registry.mais_velha().obter_nome() == 'Bruno'

    assert registry.remover('Bruno') is True
    assert registry.remover('333') is True
    assert registry.remover('999') is False
    registry.listar()
    assert capsys.readouterr().out.splitlines() == ['Ana (RG 111), 30 anos']


def test_election_has_3_places():
    election = run_solutions(LESSON, last_exercise=4)['ZonaEleitoral']()

    election.urna(2).votar('A')

    assert election.total_votos() == 1
    with pytest.raises(IndexError):
        election.urna(3)


def test_election_adds_the_votes_of_every_ballot_box(capsys):
    election = run_solutions(LESSON, last_exercise=4)['ZonaEleitoral']()
    for place, votes in enumerate([['A', 'B', 'branco'], ['B', 'xyz'], ['B', 'C', 'nulo']]):
        for vote in votes:
            election.urna(place).votar(vote)

    election.relatorio()

    assert capsys.readouterr().out.splitlines() == [
        'Total de votos: 8',
        'A: 1 votos (12.5%)',
        'B: 3 votos (37.5%)',
        'C: 1 votos (12.5%)',
        'nulo: 2 votos (25.0%)',
        'branco: 1 votos (12.5%)',
        'Vencedor: candidato B',
    ]


def test_election_without_votes_for_candidates_has_no_winner(capsys):
    election = run_solutions(LESSON, last_exercise=4)['ZonaEleitoral']()

    election.relatorio()

    assert election.vencedor() is None
    assert capsys.readouterr().out.splitlines() == [
        'Total de votos: 0',
        'A: 0 votos (0.0%)',
        'B: 0 votos (0.0%)',
        'C: 0 votos (0.0%)',
        'nulo: 0 votos (0.0%)',
        'branco: 0 votos (0.0%)',
        'Nenhum candidato recebeu votos.',
    ]


def test_election_with_a_single_vote(capsys):
    election = run_solutions(LESSON, last_exercise=4)['ZonaEleitoral']()
    election.urna(0).votar('C')

    election.relatorio()

    lines = capsys.readouterr().out.splitlines()
    assert lines[3] == 'C: 1 votos (100.0%)'
    assert lines[-1] == 'Vencedor: candidato C'


def test_the_first_candidate_wins_when_there_is_a_tie():
    election = run_solutions(LESSON, last_exercise=4)['ZonaEleitoral']()
    for vote in ['C', 'B']:
        election.urna(0).votar(vote)

    assert election.vencedor() == 'B'
