"""Expected results of exam 2 from 2022/2."""

import pytest
from notebooks import ROOT, run_solutions

EXAM = ROOT / 'exams' / 'exam-2-2022-2.ipynb'


@pytest.mark.parametrize(
    ('matrix', 'expected'),
    [
        ([[1, 1, -4], [2, -1, -2], [3, -2, 1]], [1]),
        ([[1, 2, 4], [2, 1, 2], [3, 1, 1]], []),
        (
            [[1, 2, 3, 4, 6], [1, 2, 4, 5, 7], [1, 2, 5, 7, 8], [0, 5, 7, 1, 9], [1, 2, 5, 7, 8]],
            [2, 3],
        ),
        ([[8, -3, 1], [4, -4, 2]], []),
        ([[1, 2, 3, 4], [5, 6, 7, 8], [9, 1, 2, 3]], []),
    ],
)
def test_question_1_finds_the_diagonals_with_different_values(matrix, expected):
    names = run_solutions(EXAM, last_exercise=1)

    assert names['diagonais_diferentes_acima_secundaria'](matrix) == expected


def test_question_2_1_adds_the_import_tax_to_the_cost():
    names = run_solutions(EXAM, last_exercise='2.1')

    assert names['Produto']('1', 'Acme', 100).calcularCusto() == pytest.approx(112)
    assert names['ProdutoImportado']('2', 'Sony', 100).calcularCusto() == pytest.approx(126.56)
    imported = names['ProdutoImportado']('3', 'Sony', 100, 'China', 15.0)
    assert imported.calcularCusto() == pytest.approx(128.8)


def test_question_2_1_has_default_values():
    product = run_solutions(EXAM, last_exercise='2.1')['ProdutoImportado']()

    assert [product.getEan(), product.getFabricante(), product.calcularCusto()] == ['', '', 0]


def test_question_2_2_searches_products_in_the_store():
    names = run_solutions(EXAM, last_exercise='2.2')
    store = names['ECommerce']()
    national = names['Produto']('1', 'Acme', 100)
    imported = names['ProdutoImportado']('2', 'Sony', 100)
    store.adicionaProduto(national)
    store.adicionaProduto(imported)

    assert store.custoProduto('1') == national.calcularCusto()
    assert store.custoProduto('2') == imported.calcularCusto()
    assert store.custoProduto('3') is False
    assert store.produtosFabricante('Sony') == [imported]
    assert store.produtosFabricante('Nokia') == []
