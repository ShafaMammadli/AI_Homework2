from game import initial_state, result
from search import minimax, minimax_ab, search, evaluate

def test_minimax_vs_alphabeta_same_on_empty_3x3():
    state = initial_state(3, 3)
    mv1, val1 = minimax(state)
    mv2, val2 = minimax_ab(state)
    assert mv1 == mv2
    assert val1 == val2

def test_alphabeta_blocks_immediate_threat_4x4():
    state = initial_state(4, 3)
    state = result(state, (0, 0))
    state = result(state, (1, 0))
    state = result(state, (0, 1))
    state = result(state, (2, 0))
    mv, _ = search(state, depth=3, eval_fn=evaluate, use_move_ordering=True)
    assert mv == (3, 0)

def test_search_takes_immediate_win_5x5():
    state = initial_state(5, 4)
    state = result(state, (0, 0))
    state = result(state, (1, 0))
    state = result(state, (0, 1))
    state = result(state, (1, 1))
    state = result(state, (0, 2))
    state = result(state, (1, 2))
    mv, _ = search(state, depth=3, eval_fn=evaluate, use_move_ordering=True)
    assert mv == (0, 3)
