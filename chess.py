ALPHABET = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h']

EMPTY_SPACE = 'XX'

START_BOARD = [
    ['bR', 'bH', 'bB', 'bQ', 'bK', 'bB', 'bH', 'bR'], # h8 (black)
    ['bP', 'bP', 'bP', 'bP', 'bP', 'bP', 'bP', 'bP'],
    ['XX', 'XX', 'XX', 'XX', 'XX', 'XX', 'XX', 'XX'],
    ['XX', 'XX', 'XX', 'XX', 'XX', 'XX', 'XX', 'XX'],
    ['XX', 'XX', 'XX', 'XX', 'XX', 'XX', 'XX', 'XX'],
    ['XX', 'XX', 'XX', 'XX', 'XX', 'XX', 'XX', 'XX'],
    ['wP', 'wP', 'wP', 'wP', 'wP', 'wP', 'wP', 'wP'],
    ['wR', 'wH', 'wB', 'wQ', 'wK', 'wB', 'wH', 'wR'],
] # a1 (white)

# BOARD = START_BOARD
BOARD = [
    ['bR', 'bH', 'bB', 'bQ', 'bK', 'bB', 'bH', 'bR'], # h8 (black)
    ['bP', 'bP', 'bP', 'bP', 'bP', 'bP', 'bP', 'bP'],
    ['XX', 'XX', 'XX', 'XX', 'XX', 'XX', 'XX', 'XX'],
    ['XX', 'XX', 'XX', 'XX', 'XX', 'XX', 'XX', 'XX'],
    ['XX', 'XX', 'XX', 'XX', 'XX', 'XX', 'XX', 'XX'],
    ['XX', 'XX', 'XX', 'XX', 'XX', 'wP', 'XX', 'XX'],
    ['wP', 'wP', 'wP', 'wP', 'wP', 'wP', 'XX', 'wP'],
    ['wR', 'wH', 'wB', 'wQ', 'wK', 'wB', 'wH', 'wR'],
]

def print_board():
    for row in BOARD:
        for cell in row:
            print(cell, end='  ')
        print('')

def chess_to_py_coords(chess_coords: str):
    row_num = 8 - int(chess_coords[1])
    col_letter = chess_coords[0]
    col_num = ALPHABET.index(col_letter)

    return [row_num, col_num]

def get_piece(chess_coords: str):
    row_num, col_num = chess_to_py_coords(chess_coords)

    return BOARD[row_num][col_num]

def occupied_by_friendly_piece(start_chess_coords, end_chess_coords):
    start_py_coords = chess_to_py_coords(start_chess_coords)
    end_py_coords = chess_to_py_coords(end_chess_coords)

    moving_piece_colour = BOARD[start_py_coords[0]][start_py_coords[1]][0]
    target_piece_colour = BOARD[end_py_coords[0]][end_py_coords[1]][0]

    if moving_piece_colour == target_piece_colour:
        return True
    return False

def update_board(start_chess_coords: str, end_chess_coords: str):
    start_py_coords = chess_to_py_coords(start_chess_coords)
    end_py_coords = chess_to_py_coords(end_chess_coords)

    if BOARD[end_py_coords[0]][end_py_coords[1]] != EMPTY_SPACE and occupied_by_friendly_piece(start_chess_coords, end_chess_coords):
        print('Cannot move to space occupied by friendly piece!')
        return


    if get_piece(start_chess_coords) == 'wP':
        delta = [end_py_coords[0] - start_py_coords[0], end_py_coords[1] - start_py_coords[1]]
        if delta == [-1, 0]:
            BOARD[start_py_coords[0]][start_py_coords[1]] = 'X'
            BOARD[end_py_coords[0]][end_py_coords[1]] = 'wP'
        else:
            print('wP can only move up by 1!')

    print('')


print_board()
update_board('e2', 'e3')
print_board()

def print_board_with_coords():
    print('    ' + '   '.join(ALPHABET))  # Print column headers
    for i, row in enumerate(BOARD):
        print(f"{8 - i}  " + '  '.join(row))  # Print row number and row contents

print_board_with_coords()
update_board('e2', 'e3')
print_board_with_coords()
