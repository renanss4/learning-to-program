"""Checks that apply to every notebook."""

from itertools import cycle

import pytest
from notebooks import EXAMS, LESSONS, ROOT, exercise_numbers, read_cells, run_cell, solutions

COLAB_URL = 'https://colab.research.google.com/github/renanss4/learning-to-program/blob/main/'

# The last values end the loops that read numbers until the user types 0 or -555
TYPED_VALUES = ['1', '1', '1', '1', '1', '0', '-555']

every_notebook = pytest.mark.parametrize('path', LESSONS + EXAMS, ids=lambda path: path.stem)


@every_notebook
def test_all_code_cells_run_in_order(path):
    namespace = {}
    for cell_type, source, _ in read_cells(path):
        if cell_type == 'code':
            run_cell(source, namespace, inputs=cycle(TYPED_VALUES))


@pytest.mark.parametrize('path', LESSONS, ids=lambda path: path.stem)
def test_lesson_exercises_are_numbered_in_order(path):
    numbers = exercise_numbers(path)

    assert numbers == list(range(1, len(numbers) + 1))


@every_notebook
def test_every_exercise_has_a_solution(path):
    assert exercise_numbers(path)
    assert list(solutions(path)) == exercise_numbers(path)


@every_notebook
def test_solutions_are_hidden_in_colab(path):
    solution_sources = solutions(path).values()
    hidden = [source for _, source, metadata in read_cells(path) if metadata.get('cellView')]

    assert hidden == list(solution_sources)


@every_notebook
def test_colab_badge_opens_this_notebook(path):
    _, first_cell, _ = read_cells(path)[0]

    assert f'({COLAB_URL}{path.relative_to(ROOT).as_posix()})' in first_cell


@every_notebook
def test_readme_links_to_the_notebook(path):
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    relative_path = path.relative_to(ROOT).as_posix()

    assert f'({relative_path})' in readme
    assert f'({COLAB_URL}{relative_path})' in readme
