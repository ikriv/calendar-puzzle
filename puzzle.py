#fmt: off
BLOCKED = "X"
main_board = (
    ("Jan", "Feb", "Mar", "Apr", "May", "Jun", BLOCKED),
    ("Jul", "Aug", "Sep", "Oct", "Nov", "Dec", BLOCKED),
    (1, 2, 3, 4, 5, 6, 7),
    (8, 9, 10, 11, 12, 13, 14),
    (15, 16, 17, 18, 19, 20, 21),
    (22, 23, 24, 25, 26, 27, 28),
    (29, 30, 31, BLOCKED, BLOCKED, BLOCKED, BLOCKED),
)

BOARD_X = len(main_board)
BOARD_Y = len(main_board[0])

X = 1
_ = 0

base_pieces = (
    (
        (X, X, _), 
        (_, X, _), 
        (_, X, X)
    ),
    (
        (X, X, X, X), 
        (X, _, _, _), 
    ),
    (
        (X, X, X, X), 
        (_, X, _, _), 
    ),
    (
        (X, X, X, _), 
        (_, _, X, X), 
    ),
    (
        (X, X, X), 
        (X, X, X), 
    ),
    (
        (X, X, X), 
        (X, _, X), 
    ),
    (
        (X, X, X), 
        (X, X, _), 
    ),
    (
        (X, X, X), 
        (X, _, _), 
        (X, _, _),         
    ),
)
#fmt:on


# flip across vertical axis
def flip(piece):
    return tuple(tuple(reversed(row)) for row in piece)


def rotate_90(piece):
    dy = len(piece)
    dx = len(piece[0])
    rotated = tuple(
        tuple(piece[dy - 1 - col][row] for col in range(dy)) for row in range(dx)
    )
    return rotated


def all_rotations(piece):
    result = {piece}
    for _ in range(3):
        piece = rotate_90(piece)
        result.add(piece)
    return result


def rotations_and_flips(piece):
    result = all_rotations(piece)
    flipped = flip(piece)
    if flipped != piece:
        result |= all_rotations(flipped)
    return result


def board_for(month, day):
    blocked = {month, day, BLOCKED}
    #fmt:off
    return [
        [ BLOCKED if item in blocked else None for item in row]
        for row in main_board
    ]
    #fmt:on


def place(board, piece, row, col, n):
    dy = len(piece)
    dx = len(piece[0])
    if col < 0 or col + dx > BOARD_X or row + dy > BOARD_Y:
        return False

    for c in range(dx):
        for r in range(dy):
            if piece[r][c] and board[row + r][col + c]:
                return False

    for c in range(dx):
        for r in range(dy):
            if piece[r][c]:
                board[row + r][col + c] = n

    return True


def remove(board, piece, row, col, n):
    dy = len(piece)
    dx = len(piece[0])
    if col < 0 or col + dx > BOARD_X or row + dy > BOARD_Y:
        return False

    for c in range(dx):
        for r in range(dy):
            if piece[r][c]:
                old_value = board[row + r][col + c]
                if old_value != n:
                    raise ValueError(
                        f"Board at row={row+r}, col={col+c} expected to have {n}, actual value {old_value}"
                    )
                board[row + r][col + c] = None

    return True


def is_full(board):
    return all(all(row) for row in board)


class Filler:
    def __init__(self, board, rotations_by_piece):
        self.next_piece_id = 1
        self.rotations_by_piece = rotations_by_piece
        self.pieces_left = set(rotations_by_piece.keys())
        self.board = board

    def try_fill(self):
        cell = self.first_empty()
        if cell is None:
            return True
        row, col = cell

        for piece in list(self.pieces_left):
            for rotation in self.rotations_by_piece[piece]:
                # line up the first filled square of the top row with the empty cell
                left = col - rotation[0].index(X)
                if place(self.board, rotation, row, left, self.next_piece_id):
                    self.pieces_left.remove(piece)
                    self.next_piece_id += 1
                    if self.try_fill():
                        return True
                    self.next_piece_id -= 1
                    self.pieces_left.add(piece)
                    remove(self.board, rotation, row, left, self.next_piece_id)
        return False

    def first_empty(self):
        for row in range(BOARD_Y):
            for col in range(BOARD_X):
                if self.board[row][col] is None:
                    return row, col
        return None


def main():
    board = board_for("Dec", 30)
    rotations_by_piece = {
        idx: rotations_and_flips(piece) for idx, piece in enumerate(base_pieces)
    }
    filler = Filler(board, rotations_by_piece)
    filler.try_fill()

    for row in board:
        for item in row:
            print(f"{item!s:<5}", end="")
        print()


if __name__ == "__main__":
    main()
