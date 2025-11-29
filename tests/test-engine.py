from game import initial_state, result, winner, terminal, utility

def test_initial_state_empty_board():
    state = initial_state(3, 3)
    assert state.m == 3
    assert state.k == 3
    for row in state.board:
        assert all(cell is None for cell in row)
    assert state.to_move == 'X'

def test_simple_row_win():
    state = initial_state(3, 3)
    state = result(state, (0, 0))
    state = result(state, (1, 0))
    state = result(state, (0, 1))
    state = result(state, (1, 1))
    state = result(state, (0, 2))
    assert winner(state) == 'X'
    assert terminal(state)
    assert utility(state) == 1

def test_draw_3x3():
    state = initial_state(3, 3)
    moves = [
        (0, 0), (1, 1),
        (0, 1), (0, 2),
        (2, 0), (1, 0),
        (1, 2), (2, 1),
        (2, 2)
    ]
    for mv in moves:
        state = result(state, mv)
    assert winner(state) is None
    assert terminal(state)
    assert utility(state) == 0

def test_general_k_in_row_vertical():
    state = initial_state(4, 3)
    state = result(state, (0, 1))
    state = result(state, (0, 0))
    state = result(state, (1, 1))
    state = result(state, (1, 0))
    state = result(state, (2, 1))
    assert winner(state) == 'X'
    assert terminal(state)
    assert utility(state) == 1
