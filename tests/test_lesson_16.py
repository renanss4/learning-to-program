"""Expected behavior of the classes in lesson 16, inheritance."""

from calendar import monthrange

import pytest
from notebooks import ROOT, run_solutions

LESSON = ROOT / 'lessons' / '16-inheritance.ipynb'


@pytest.mark.parametrize(
    ('day', 'month', 'year', 'expected'),
    [
        (31, 12, 2023, '31/12/2023'),
        (1, 1, 1, '01/01/1'),
        (30, 4, 2023, '30/04/2023'),
        (28, 2, 2023, '28/02/2023'),
        (29, 2, 2024, '29/02/2024'),
        (29, 2, 2000, '29/02/2000'),
    ],
)
def test_date_accepts_the_days_of_the_calendar(day, month, year, expected):
    date = run_solutions(LESSON, last_exercise=1)['Data']()

    assert date.alterar(day, month, year) is True
    assert str(date) == expected


@pytest.mark.parametrize(
    ('day', 'month', 'year'),
    [
        (0, 1, 2023),
        (32, 1, 2023),
        (31, 4, 2023),
        (30, 2, 2024),
        (29, 2, 2023),
        (29, 2, 1900),
        (1, 0, 2023),
        (1, 13, 2023),
        (1, 1, 0),
    ],
)
def test_date_refuses_days_that_do_not_exist(day, month, year):
    date_class = run_solutions(LESSON, last_exercise=1)['Data']
    date = date_class(5, 6, 2020)

    assert date.alterar(day, month, year) is False
    assert str(date) == '05/06/2020'
    assert str(date_class(day, month, year)) == '01/01/2000'


@pytest.mark.parametrize('month', range(1, 13))
def test_date_knows_the_last_day_of_each_month(month):
    date = run_solutions(LESSON, last_exercise=1)['Data']()
    last_day = monthrange(2023, month)[1]

    assert date.alterar(last_day, month, 2023) is True
    assert date.alterar(last_day + 1, month, 2023) is False


@pytest.mark.parametrize(
    ('class_name', 'attribute'),
    [
        ('Pessoa', 'nome'),
        ('Pessoa', 'endereco'),
        ('Pessoa', 'telefone'),
        ('Pessoa', 'email'),
        ('Funcionario', 'sala'),
        ('Funcionario', 'data_admissao'),
        ('Professor', 'horas_aula'),
        ('Professor', 'horas_pesquisa'),
        ('Servidor', 'titulacao'),
    ],
)
def test_attribute_can_be_read_and_changed_with_methods(class_name, attribute):
    class_ = run_solutions(LESSON, last_exercise=1)[class_name]
    person = class_('Ana', **({} if attribute == 'nome' else {attribute: 'first'}))

    assert getattr(person, f'obter_{attribute}')() == ('Ana' if attribute == 'nome' else 'first')
    getattr(person, f'alterar_{attribute}')('second')
    assert getattr(person, f'obter_{attribute}')() == 'second'


@pytest.mark.parametrize(
    ('class_name', 'attribute', 'valid', 'invalid', 'default'),
    [
        ('Estudante', 'graduacao', 'formando', 'mestre', 'calouro'),
        ('Funcionario', 'salario', 1500, -1, 0),
        ('Servidor', 'carga_horaria', 20, 30, 40),
    ],
)
def test_attribute_with_rules_refuses_invalid_values(
    class_name, attribute, valid, invalid, default
):
    class_ = run_solutions(LESSON, last_exercise=1)[class_name]
    person = class_('Ana', **{attribute: valid})
    read, change = getattr(person, f'obter_{attribute}'), getattr(person, f'alterar_{attribute}')

    assert read() == valid
    assert change(invalid) is False
    assert read() == valid
    assert change(default) is True
    assert read() == default
    assert getattr(class_('Ana', **{attribute: invalid}), f'obter_{attribute}')() == default


def test_every_class_has_its_own_description():
    names = run_solutions(LESSON, last_exercise=1)
    classes = ['Pessoa', 'Estudante', 'Funcionario', 'Professor', 'Servidor']

    assert [names[class_name]('Ana').informar_descricao() for class_name in classes] == [
        'Pessoa Ana',
        'Estudante Ana',
        'Funcionário Ana',
        'Professor Ana',
        'Servidor Ana',
    ]


def test_numbers_start_at_zero():
    names = run_solutions(LESSON, last_exercise=1)
    teacher = names['Professor']('Ana')

    assert [teacher.obter_sala(), teacher.obter_salario()] == [0, 0]
    assert [teacher.obter_horas_aula(), teacher.obter_horas_pesquisa()] == [0, 0]


@pytest.mark.parametrize('class_name', ['Professor', 'Servidor'])
def test_employees_inherit_the_data_of_a_person(class_name):
    names = run_solutions(LESSON, last_exercise=1)

    employee = names[class_name]('Ana', email='ana@example.com', sala=301, salario=5000)

    assert isinstance(employee, names['Funcionario'])
    assert employee.obter_email() == 'ana@example.com'
    assert [employee.obter_sala(), employee.obter_salario()] == [301, 5000]
    assert str(employee.obter_data_admissao()) == '01/01/2000'


def test_dealer_shows_only_the_available_ads(capsys):
    names = run_solutions(LESSON, last_exercise=2)
    dealer = names['Revenda']()
    car = dealer.novo_anuncio(names['Carro']('VW', 'Gol', 2015, 80000), 35000)
    dealer.novo_anuncio(names['Moto']('Honda', 'Biz', 2020, 12000), 9000)
    dealer.novo_anuncio(names['BicicletaEletrica']('Caloi', 'E-Vibe', 2022), 7000)

    dealer.mostrar_anuncios()

    assert [line.strip() for line in capsys.readouterr().out.splitlines()] == [
        'Vitrine:',
        'Carro VW Gol (2015), 80000 km - R$ 35000.00',
        'Moto Honda Biz (2020), 12000 km - R$ 9000.00',
        'Bicicleta elétrica Caloi E-Vibe (2022) - R$ 7000.00',
    ]

    assert dealer.realizar_venda(car, 33500) is True
    assert dealer.realizar_venda(car, 33500) is False
    dealer.mostrar_anuncios()
    assert 'Gol' not in capsys.readouterr().out
    dealer.mostrar_vendas()
    assert [line.strip() for line in capsys.readouterr().out.splitlines()] == [
        'Vendas:',
        'Carro VW Gol (2015), 80000 km - R$ 35000.00 | vendido por R$ 33500.00',
    ]


def test_dealer_finds_the_most_expensive_sale(capsys):
    names = run_solutions(LESSON, last_exercise=2)
    dealer = names['Revenda']()

    dealer.mostrar_venda_mais_cara()
    for model, price in [('Gol', 30000), ('Uno', 45000), ('Ka', 20000)]:
        ad = dealer.novo_anuncio(names['Carro']('Marca', model, 2015, 80000), 1)
        dealer.realizar_venda(ad, price)
        dealer.mostrar_venda_mais_cara()

    assert capsys.readouterr().out.splitlines() == [
        'Nenhuma venda realizada.',
        'Venda mais cara: Gol por R$ 30000.00',
        'Venda mais cara: Uno por R$ 45000.00',
        'Venda mais cara: Uno por R$ 45000.00',
    ]
