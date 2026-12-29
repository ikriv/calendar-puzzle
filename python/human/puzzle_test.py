from puzzle import (
    base_pieces,
    flip,
    rotate_90,
    rotations_and_flips,
    board_for,
    place,
    remove,
    X,
    _,
    BLOCKED,
)

#fmt: off
flipped_pieces = (
    (
        (_, X, X), 
        (_, X, _), 
        (X, X, _)
    ),
    (
        (X, X, X, X), 
        (_, _, _, X), 
    ),
    (
        (X, X, X, X), 
        (_, _, X, _), 
    ),
    (
        (_, X, X, X), 
        (X, X, _, _), 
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
        (_, X, X), 
    ),
    (
        (X, X, X), 
        (_, _, X), 
        (_, _, X),         
    ),
)


def test_flip():
    for idx, piece in enumerate(base_pieces):
        assert flip(piece) == flipped_pieces[idx]

#fmt: off
rotated_pieces = (
    (
        (_, _, X), 
        (X, X, X), 
        (X, _, _)
    ),
    (
        (X, X), 
        (_, X), 
        (_, X),
        (_, X), 
    ),
    (
        (_, X), 
        (X, X), 
        (_, X),
        (_, X), 
    ),
    (
        (_, X), 
        (_, X), 
        (X, X),
        (X, _), 
    ),
    (
        (X, X),
        (X, X),
        (X, X),                
    ),
    (
        (X, X),
        (_, X),
        (X, X),                
    ),
    (
        (X, X),
        (X, X),
        (_, X),                
    ),
    (
        (X, X, X), 
        (_, _, X), 
        (_, _, X),         
    ),
)


def test_rotate():
    for idx, piece in enumerate(base_pieces):
        expected = rotated_pieces[idx]
        actual = rotate_90(piece)
        assert expected == actual, f"Error rotating piece {piece}.\nExpected {expected},\nactual   {actual}"

def test_rotations_and_flips():
    piece = (
                (X,X,X), 
                (X,_,_)
            )
    expected = {
        (
            (X,X,X), 
            (X,_,_)
        ),
        (
            (X,X), 
            (_,X),
            (_,X)            
        ),
        (
            (_,_,X), 
            (X,X,X)
        ),
        (
            (X,_), 
            (X,_),
            (X,X)            
        ),
        (
            (X,X,X), 
            (_,_,X)
        ),
        (
            (_,X), 
            (_,X),
            (X,X)            
        ),
        (
            (X,_,_), 
            (X,X,X)
        ),
        (
            (X,X), 
            (X,_),
            (X,_)            
        ),
    }

    assert rotations_and_flips(piece) == expected


def test_board_for():
    #fmt:off
    board_for_sep_2 = [
        [None, None, None, None, None, None, BLOCKED],
        [None, None, BLOCKED, None, None, None, BLOCKED],
        [None, BLOCKED, None, None, None, None, None],
        [None, None, None, None, None, None, None],
        [None, None, None, None, None, None, None],        
        [None, None, None, None, None, None, None],        
        [None, None, None, BLOCKED, BLOCKED, BLOCKED, BLOCKED],
    ]
    #fmt:on
    assert board_for("Sep", 2) == board_for_sep_2

def test_place_out_of_bounds():
    #fmt:off
    board = [
        [None, None, None, None, None, None, BLOCKED],
        [None, None, BLOCKED, None, None, None, BLOCKED],
        [None, BLOCKED, None, None, None, None, None],
        [None, None, None, None, None, None, None],
        [None, None, None, None, None, None, None],        
        [None, None, None, None, None, None, None],        
        [None, None, None, BLOCKED, BLOCKED, BLOCKED, BLOCKED],
    ]
    piece = ((X,X),(X,X))
    #fmt:on
    assert place(board,piece, 6, 1, 4) == False

def test_place_blocked():
    #fmt:off
    board = [
        [None, None, None, None, None, None, BLOCKED],
        [None, None, BLOCKED, None, None, None, BLOCKED],
        [None, BLOCKED, None, None, None, None, None],
        [None, None, None, None, None, None, None],
        [None, None, None, None, None, None, None],        
        [None, None, None, None, None, None, None],        
        [None, None, None, BLOCKED, BLOCKED, BLOCKED, BLOCKED],
    ]
    piece = ((X,X),(X,X))
    #fmt:on
    assert place(board,piece, 2, 1, 4) == False

def test_place_case_1():
    #fmt:off
    board = [
        [None, None, None, None, None, None, BLOCKED],
        [None, None, BLOCKED, None, None, None, BLOCKED],
        [None, BLOCKED, None, None, None, None, None],
        [None, None, None, None, None, None, None],
        [None, None, None, None, None, None, None],        
        [None, None, None, None, None, None, None],        
        [None, None, None, BLOCKED, BLOCKED, BLOCKED, BLOCKED],
    ]
    piece = ((X,X),(X,X))
    #fmt:on
    assert place(board,piece, 2, 2, 4) == True
    new_board = [
        [None, None, None, None, None, None, BLOCKED],
        [None, None, BLOCKED, None, None, None, BLOCKED],
        [None, BLOCKED, 4, 4, None, None, None],
        [None, None, 4, 4, None, None, None],
        [None, None, None, None, None, None, None],        
        [None, None, None, None, None, None, None],        
        [None, None, None, BLOCKED, BLOCKED, BLOCKED, BLOCKED],
    ]
    assert board == new_board

def test_place_case_2():
    #fmt:off
    board = [
        [None, None, None, None, None, None, BLOCKED],
        [None, None, BLOCKED, None, None, None, BLOCKED],
        [None, BLOCKED, None, None, None, None, None],
        [None, None, None, None, None, None, None],
        [None, None, None, None, None, None, None],        
        [None, None, None, None, None, None, None],        
        [None, None, None, BLOCKED, BLOCKED, BLOCKED, BLOCKED],
    ]
    piece = ((_,X),(X,X))
    #fmt:on
    assert place(board,piece, 1, 2, 4) == True
    new_board = [
        [None, None, None, None, None, None, BLOCKED],
        [None, None, BLOCKED, 4, None, None, BLOCKED],
        [None, BLOCKED, 4, 4, None, None, None],
        [None, None, None, None, None, None, None],
        [None, None, None, None, None, None, None],        
        [None, None, None, None, None, None, None],        
        [None, None, None, BLOCKED, BLOCKED, BLOCKED, BLOCKED],
    ]
    assert board == new_board

def test_place_conflict_with_another_piece():
    #fmt:off
    board = [
        [None, None, None, None, None, None, BLOCKED],
        [None, None, BLOCKED, None, None, None, BLOCKED],
        [None, BLOCKED, 3, None, None, None, None],
        [None, None, None, None, None, None, None],
        [None, None, None, None, None, None, None],        
        [None, None, None, None, None, None, None],        
        [None, None, None, BLOCKED, BLOCKED, BLOCKED, BLOCKED],
    ]
    piece = ((_,X),(X,X))
    #fmt:on
    assert place(board,piece, 1, 2, 4) == False


def test_remove():
    #fmt:off
    piece = ((_,X),(X,X))
    #fmt:on
    board = [
        [None, None, None, None, None, None, BLOCKED],
        [None, None, BLOCKED, 4, None, None, BLOCKED],
        [None, BLOCKED, 4, 4, None, None, None],
        [None, None, None, None, None, None, None],
        [None, None, None, None, None, None, None],        
        [None, None, None, None, None, None, None],        
        [None, None, None, BLOCKED, BLOCKED, BLOCKED, BLOCKED],
    ]

    new_board = [
        [None, None, None, None, None, None, BLOCKED],
        [None, None, BLOCKED, None, None, None, BLOCKED],
        [None, BLOCKED, None, None, None, None, None],
        [None, None, None, None, None, None, None],
        [None, None, None, None, None, None, None],        
        [None, None, None, None, None, None, None],        
        [None, None, None, BLOCKED, BLOCKED, BLOCKED, BLOCKED],
    ]

    remove(board, piece, 1, 2, 4)

    assert board == new_board


def test_place_and_remove_at_edges():
    piece = ((X, X), (X, X))
    # bottom edge, then right edge
    for row, col in ((5, 0), (2, 5)):
        board = board_for("Jan", 1)
        assert place(board, piece, row, col, 4) == True
        assert [board[row + r][col + c] for r in (0, 1) for c in (0, 1)] == [4] * 4
        assert remove(board, piece, row, col, 4) == True
        assert board == board_for("Jan", 1)


def test_place_past_edges():
    piece = ((X, X), (X, X))
    for row, col in ((6, 0), (2, 6), (2, -1)):
        board = board_for("Jan", 1)
        assert place(board, piece, row, col, 4) == False
        assert board == board_for("Jan", 1)
