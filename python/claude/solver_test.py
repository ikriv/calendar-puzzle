import pytest

from solver import DAYS, LABELS, MONTHS, PIECES, SHAPES, offsets_from_first, solve


def check(solution, month, day):
    """Fail unless the solution is valid: right pieces, no overlaps, right date visible."""
    assert sorted(solution) == list(range(len(PIECES)))  # each piece used exactly once
    for piece, cells in solution.items():
        assert offsets_from_first(cells) in SHAPES[piece]

    covered = [cell for cells in solution.values() for cell in cells]
    assert len(covered) == len(set(covered))
    visible = [label for cell, label in LABELS.items() if cell not in covered]
    assert visible == [month, str(day)]


def test_number_of_orientations():
    # A piece has 8 orientations, or fewer if it is symmetric.
    assert [len(shapes) for shapes in SHAPES] == [4, 8, 8, 8, 2, 4, 8, 4]


@pytest.mark.parametrize("month", MONTHS)
def test_every_day_has_a_solution(month):
    for day in DAYS:
        check(next(solve(month, day)), month, day)


# These counts match the JavaScript version and python/human.
@pytest.mark.parametrize("month, day, count", [("Dec", 29, 54), ("Jan", 1, 64), ("Jul", 17, 109)])
def test_all_solutions(month, day, count):
    solutions = list(solve(month, day))
    for solution in solutions:
        check(solution, month, day)
    distinct = {frozenset(map(frozenset, solution.values())) for solution in solutions}
    assert len(solutions) == len(distinct) == count


def test_not_on_the_board():
    with pytest.raises(ValueError):
        solve("Dec", 32)
