"""Calendar puzzle solver, functional style: nothing is changed in place.

Usage: python solver.py [month day], e.g. python solver.py Dec 29. Default is today.

A cell is a (row, col) tuple. Tuples compare by row first, then by column, so min()
of a set of cells is the first one in reading order.
"""

import argparse
from datetime import date

# A dot marks a square of the 7x7 grid that is not part of the board.
BOARD = """
    Jan Feb Mar Apr May Jun .
    Jul Aug Sep Oct Nov Dec .
    1   2   3   4   5   6   7
    8   9   10  11  12  13  14
    15  16  17  18  19  20  21
    22  23  24  25  26  27  28
    29  30  31  .   .   .   .
"""

# X is a filled square, a dot is an empty one. Slashes separate the rows.
PIECES = (
    "XX. / .X. / .XX",
    "XXXX / X...",
    "XXXX / .X..",
    "XXX. / ..XX",
    "XXX / XXX",
    "XXX / X.X",
    "XXX / XX.",
    "XXX / X.. / X..",
)

# {cell: label} for the real squares only.
LABELS = {
    (row, col): label
    for row, line in enumerate(BOARD.split("\n")[1:-1])
    for col, label in enumerate(line.split())
    if label != "."
}
MONTHS = [label for label in LABELS.values() if label.isalpha()]
DAYS = [int(label) for label in LABELS.values() if label.isdigit()]


def parse_piece(text):
    return {
        (row, col)
        for row, line in enumerate(text.split(" / "))
        for col, symbol in enumerate(line)
        if symbol == "X"
    }


def rotate(cells):
    # Coordinates may become negative. That's fine: only relative positions matter.
    return {(col, -row) for row, col in cells}


def mirror(cells):
    return {(row, -col) for row, col in cells}


def offsets_from_first(cells):
    first_row, first_col = min(cells)
    return frozenset((row - first_row, col - first_col) for row, col in cells)


def orientations(cells):
    """All distinct rotations and flips, as offsets from the first filled square."""
    shapes = set()  # a set, because symmetric pieces repeat the same shape
    for side in (cells, mirror(cells)):
        for _ in range(4):
            shapes.add(offsets_from_first(side))
            side = rotate(side)
    return shapes


# SHAPES[piece] is the set of all orientations of that piece.
SHAPES = [orientations(parse_piece(text)) for text in PIECES]


def fill(free, pieces_left):
    """Yield every way to cover the free cells with the given pieces.

    Each result is a dict {piece number: cells it covers}.
    """
    if not free:
        yield {}  # nothing to cover: one solution, with no pieces in it
        return

    # Something must cover the first free cell. If no piece can, this is a dead end.
    # All cells before it are taken, so it has to be the first square of its piece.
    first_row, first_col = min(free)
    for piece in pieces_left:
        for shape in SHAPES[piece]:
            cells = {(first_row + row, first_col + col) for row, col in shape}
            # This also rejects cells outside the board, because they are never free.
            if cells <= free:
                # The recursive call gets new sets, so there is nothing to undo later.
                for rest in fill(free - cells, pieces_left - {piece}):
                    yield {piece: cells} | rest


def solve(month, day):
    """Yield all solutions for a date, e.g. solve("Dec", 29).

    Solutions are found one by one as you ask for them: next(solve(...)) is quick, and
    list(solve(...)) finds them all.
    """
    if month not in MONTHS or day not in DAYS:
        raise ValueError(f"Not on the board: {month} {day}")
    visible = {month, str(day)}
    free = frozenset(cell for cell, label in LABELS.items() if label not in visible)
    return fill(free, frozenset(range(len(PIECES))))


def render(solution):
    """The board as text: piece numbers 1 to 8, plus the labels left visible."""
    piece_at = {cell: piece + 1 for piece, cells in solution.items() for cell in cells}
    contents = LABELS | piece_at  # pieces hide the labels under them
    return "\n".join(
        "".join(f"{contents.get((row, col), ''):<5}" for col in range(7)).rstrip()
        for row in range(7)
    )


def main():
    today = date.today()
    parser = argparse.ArgumentParser(description="Calendar puzzle solver")
    parser.add_argument("month", nargs="?", choices=MONTHS, default=MONTHS[today.month - 1])
    parser.add_argument("day", nargs="?", type=int, choices=DAYS, default=today.day)
    args = parser.parse_args()
    print(render(next(solve(args.month, args.day))))


if __name__ == "__main__":
    main()
