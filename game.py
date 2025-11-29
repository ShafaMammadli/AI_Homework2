from __future__ import annotations
from dataclasses import dataclass
from typing import List, Optional, Iterable, Tuple


Player = str  
Move = Tuple[int, int] 


@dataclass(frozen=True)
class GameState:
    board: Tuple[Tuple[Optional[Player], ...], ...]
    to_move: Player
    m: int
    k: int


def initial_state(m: int = 3, k: int = 3) -> GameState:
    empty_row = (None,) * m
    board = tuple(empty_row for _ in range(m))
    return GameState(board=board, to_move='X', m=m, k=k)


def player(state: GameState) -> Player:
    return state.to_move


def actions(state: GameState) -> Iterable[Move]:
    m = state.m
    moves: List[Move] = []
    for r in range(m):
        for c in range(m):
            if state.board[r][c] is None:
                moves.append((r, c))
    return moves


def result(state: GameState, move: Move) -> GameState:

    r, c = move
    if state.board[r][c] is not None:
        raise ValueError(f"Illegal move: cell ({r}, {c}) is not empty")

    m, k = state.m, state.k
    board_list = [list(row) for row in state.board]
    board_list[r][c] = state.to_move
    new_board = tuple(tuple(row) for row in board_list)
    next_player = 'O' if state.to_move == 'X' else 'X'
    return GameState(board=new_board, to_move=next_player, m=m, k=k)


def _check_winner_on_lines(lines: Iterable[List[Optional[Player]]]) -> Optional[Player]:
 
    for line in lines:
        if line[0] is not None and all(cell == line[0] for cell in line):
            return line[0]
    return None


def winner(state: GameState) -> Optional[Player]:

    m, k = state.m, state.k
    board = state.board

    directions = [
        (1, 0),  
        (0, 1),  
        (1, 1),   
        (1, -1),  
    ]

    lines: List[List[Optional[Player]]] = []

    for r in range(m):
        for c in range(m):
            for dr, dc in directions:
                end_r = r + (k - 1) * dr
                end_c = c + (k - 1) * dc
                if 0 <= end_r < m and 0 <= end_c < m:
                    line = [
                        board[r + i * dr][c + i * dc]
                        for i in range(k)
                    ]
                    lines.append(line)

    return _check_winner_on_lines(lines)


def terminal(state: GameState) -> bool:
    
    if winner(state) is not None:
        return True

    for row in state.board:
        if any(cell is None for cell in row):
            return False
    return True


def utility(state: GameState) -> Optional[int]:
  
    w = winner(state)
    if w == 'X':
        return 1
    if w == 'O':
        return -1
    if terminal(state):
        return 0
    return None
