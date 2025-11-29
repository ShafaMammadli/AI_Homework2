from __future__ import annotations
from game import GameState, initial_state, result, actions, winner, terminal
from search import minimax_ab, search, evaluate

def print_board(state: GameState) -> None:
    m = state.m
    print()
    for r in range(m):
        row = []
        for c in range(m):
            cell = state.board[r][c]
            row.append(cell if cell is not None else '.')
        print(' '.join(row))
    print()

def human_move(state: GameState):
    legal = set(actions(state))
    while True:
        raw = input("row col: ")
        try:
            r, c = map(int, raw.split())
            if (r, c) in legal:
                return (r, c)
        except:
            pass
        print("Invalid.")

def ai_move(state: GameState):
    m, k = state.m, state.k
    if m == 3 and k == 3:
        mv, _ = minimax_ab(state)
        return mv
    mv, _ = search(state, depth=3, eval_fn=evaluate, use_move_ordering=True)
    return mv

def play_game(m=3, k=3, human_is='O'):
    state = initial_state(m, k)
    print_board(state)

    while not terminal(state):
        if state.to_move == human_is:
            mv = human_move(state)
        else:
            mv = ai_move(state)
            print("AI:", mv)
        state = result(state, mv)
        print_board(state)

    w = winner(state)
    if w is None:
        print("Draw")
    else:
        print("Winner:", w)

if __name__ == "__main__":
    play_game()
