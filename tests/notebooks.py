"""Helpers to read the notebooks and run their code cells.

The cells run with `exec` instead of a Jupyter kernel, so the tests are fast and
need no extra dependencies.
"""

import ast
import contextlib
import io
import json
import re
from pathlib import Path

ROOT = Path(__file__).parent.parent
LESSONS = sorted((ROOT / 'lessons').glob('*.ipynb'))
EXAMS = sorted((ROOT / 'exams').glob('*.ipynb'))

SOLUTION_TITLE = '# @title Resolução'
EXERCISE_HEADING = re.compile(r'### (?:Exercício|Questão) ([\d.]+)')


def read_cells(path):
    """Return the notebook cells as (cell_type, source, metadata) tuples."""
    notebook = json.loads(path.read_text(encoding='utf-8'))
    return [
        (cell['cell_type'], ''.join(cell['source']), cell['metadata']) for cell in notebook['cells']
    ]


def exercise_number(source):
    """Return the number in an exercise heading, such as 3 or '3.1', or None in other texts."""
    heading = EXERCISE_HEADING.match(source)
    if heading is None:
        return None
    number = heading.group(1)
    return int(number) if number.isdigit() else number


def exercise_numbers(path):
    """Return the exercise numbers, in the order they appear in the notebook."""
    numbers = [exercise_number(source) for _, source, _ in read_cells(path)]
    return [number for number in numbers if number is not None]


def solutions(path):
    """Return a dictionary with the source of the solution of each exercise."""
    found = {}
    exercise = None
    for _, source, _ in read_cells(path):
        if exercise_number(source) is not None:
            exercise = exercise_number(source)
        elif source.startswith(SOLUTION_TITLE):
            found[exercise] = source
    return found


def run_cell(source, namespace=None, inputs=()):
    """Run a code cell and return what it shows.

    Like in a notebook, the value of an expression in the last line is also shown.
    Each call to `input` receives the next value of `inputs`, and the output has the
    prompt followed by that value, as if someone had typed it.
    """
    namespace = {} if namespace is None else namespace
    typed_values = iter(inputs)

    def fake_input(prompt=''):
        value = str(next(typed_values))
        print(f'{prompt}{value}')
        return value

    namespace['input'] = fake_input
    tree = ast.parse(source)
    last_expression = None
    if tree.body and isinstance(tree.body[-1], ast.Expr):
        last_expression = ast.Expression(tree.body.pop().value)

    output = io.StringIO()
    with contextlib.redirect_stdout(output):
        exec(compile(tree, '<cell>', 'exec'), namespace)
        if last_expression is not None:
            value = eval(compile(last_expression, '<cell>', 'eval'), namespace)
            if value is not None:
                print(repr(value))
    return output.getvalue().rstrip('\n')


def run_solutions(path, last_exercise):
    """Run the code cells in order, up to the solution of `last_exercise`.

    Return the names they define. A solution may use the functions and the data defined in
    the previous cells, or define again a function that has the same name.
    """
    last_solution = solutions(path)[last_exercise]
    namespace = {}
    for cell_type, source, _ in read_cells(path):
        if cell_type == 'code':
            run_cell(source, namespace)
        if source == last_solution:
            break
    return namespace
