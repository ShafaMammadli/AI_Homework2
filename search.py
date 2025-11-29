from __future__ import annotations
from typing import Callable, Optional, Tuple, List

from game import GameState, actions, result, terminal, utility, player, winner


EvalFn = Callable[[GameState], float]


def minimax(state: GameState) -> Tuple[Optional[Tuple[int, int]], float]:
    
    if terminal(state):
        u = utility(state)
        assert u is not None
        return None, float(u)

    current_player = player(state)

    def max_value(s: GameState) -> float:
        if terminal(s):
            u = utility(s)
            assert u is not None
            return float(u)
        v = float('-inf')
        best_moves = []
        for move in sorted(actions(s)):
            v2 = min_value(result(s, move))
            if v2 > v:
                v = v2
                best_moves = [move]
            elif v2 == v:
                best_moves.append(move)
        return v

    def min_value(s: GameState) -> float:
        if terminal(s):
            u = utility(s)
            assert u is not None
            return float(u)
        v = float('inf')
        best_moves = []
        for move in sorted(actions(s)):
            v2 = max_value(result(s, move))
            if v2 < v:
                v = v2
                best_moves = [move]
            elif v2 == v:
                best_moves.append(move)
        return v

    best_move = None
    if current_player == 'X': 
        best_val = float('-inf')
        for move in sorted(actions(state)):
            val = min_value(result(state, move))
            if val > best_val:
                best_val = val
                best_move = move
        return best_move, best_val
    else: 
        best_val = float('inf')
        for move in sorted(actions(state)):
            val = max_value(result(state, move))
            if val < best_val:
                best_val = val
                best_move = move
        return best_move, best_val


def minimax_ab(state: GameState) -> Tuple[Optional[Tuple[int, int]], float]:
    """
    Minimax with Alpha-Beta pruning.
    Returns (best_move, value).

    For 3x3 (k=3) this should produce the same best_move
    as plain minimax().
    """
    if terminal(state):
        u = utility(state)
        assert u is not None
        return None, float(u)

    current_player = player(state)

    def max_value(s: GameState, alpha: float, beta: float) -> float:
        if terminal(s):
            u = utility(s)
            assert u is not None
            return float(u)
        v = float('-inf')
        for move in sorted(actions(s)):
            v = max(v, min_value(result(s, move), alpha, beta))
            if v >= beta:
                return v
            alpha = max(alpha, v)
        return v

    def min_value(s: GameState, alpha: float, beta: float) -> float:
        if terminal(s):
            u = utility(s)
            assert u is not None
            return float(u)
        v = float('inf')
        for move in sorted(actions(s)):
            v = min(v, max_value(result(s, move), alpha, beta))
            if v <= alpha:
                return v
            beta = min(beta, v)
        return v

    best_move = None
    alpha, beta = float('-inf'), float('inf')

    if current_player == 'X':  
        best_val = float('-inf')
        for move in sorted(actions(state)):
            val = min_value(result(state, move), alpha, beta)
            if val > best_val or best_move is None:
                best_val = val
                best_move = move
            alpha = max(alpha, best_val)
        return best_move, best_val
    else: 
        best_val = float('inf')
        for move in sorted(actions(state)):
            val = max_value(result(state, move), alpha, beta)
            if val < best_val or best_move is None:
                best_val = val
                best_move = move
            beta = min(beta, best_val)
        return best_move, best_val



def evaluate(state: GameState) -> float:
    """

    Idea:
    - Consider every k-length line (row/col/diagonal).
    - If a line contains both X and O, it's blocked -> score 0.
    - Otherwise, score based on how many of X or O are in the line:
        X-only line with n marks: 10^(n-1)
        O-only line with n marks: -10^(n-1)
    - Sum over all lines.

    This is symmetric and rewards immediate wins/threats.
    """
    u = utility(state)
    if u is not None:
        return float(u) * 1_000_000 

    m, k = state.m, state.k
    board = state.board

    directions = [
        (1, 0), 
        (0, 1),   
        (1, 1),  
        (1, -1),  
    ]

    score = 0.0

    for r in range(m):
        for c in range(m):
            for dr, dc in directions:
                end_r = r + (k - 1) * dr
                end_c = c + (k - 1) * dc
                if 0 <= end_r < m and 0 <= end_c < m:
                    line: List[Optional[str]] = [
                        board[r + i * dr][c + i * dc]
                        for i in range(k)
                    ]
                    xs = line.count('X')
                    os = line.count('O')
                    if xs > 0 and os > 0:
                        continue  # blocked line
                    if xs == 0 and os == 0:
                        continue 
                    n = xs if xs > 0 else os
                    base = 10 ** (n - 1)
                    if xs > 0:
                        score += base
                    else:
                        score -= base

    return score


# ---------- Depth-limited Alpha-Beta search with move ordering ----------

def _ordered_actions(state: GameState, eval_fn: EvalFn) -> List[Tuple[int, int]]:
    """
    - Evaluate each move's resulting state using eval_fn (shallow probe).
    - If X to move (Max), sort moves by descending eval.
    - If O to move (Min), sort by ascending eval.
    """
    moves = list(actions(state))
    if not moves:
        return moves

    scored_moves = []
    for mv in moves:
        child = result(state, mv)
        scored_moves.append((mv, eval_fn(child)))

    is_max = (player(state) == 'X')
    scored_moves.sort(key=lambda x: x[1], reverse=is_max)
    return [mv for mv, _ in scored_moves]


def search(state: GameState, depth: int, eval_fn: EvalFn = evaluate,
           use_move_ordering: bool = True) -> Tuple[Optional[Tuple[int, int]], float]:
    """
    Depth-limited minimax with alpha-beta pruning and heuristic evaluation.

    Parameters
    ----------
    state : GameState
        Current game state.
    depth : int
        Remaining search depth. When depth == 0, eval_fn is used.
    eval_fn : callable
        Heuristic evaluation function.
    use_move_ordering : bool
        Whether to apply move ordering to improve pruning.

    Returns
    -------
    (best_move, value)
    """
    if depth < 0:
        raise ValueError("Depth must be >= 0")

    if terminal(state):
        u = utility(state)
        assert u is not None
        return None, float(u)

    current_player = player(state)

    def max_value(s: GameState, d: int, alpha: float, beta: float) -> float:
        if terminal(s):
            u = utility(s)
            assert u is not None
            return float(u)
        if d == 0:
            return eval_fn(s)

        if use_move_ordering:
            moves = _ordered_actions(s, eval_fn)
        else:
            moves = sorted(actions(s))

        v = float('-inf')
        for mv in moves:
            child = result(s, mv)
            v = max(v, min_value(child, d - 1, alpha, beta))
            if v >= beta:
                return v
            alpha = max(alpha, v)
        return v

    def min_value(s: GameState, d: int, alpha: float, beta: float) -> float:
        if terminal(s):
            u = utility(s)
            assert u is not None
            return float(u)
        if d == 0:
            return eval_fn(s)

        if use_move_ordering:
            moves = _ordered_actions(s, eval_fn)
        else:
            moves = sorted(actions(s))

        v = float('inf')
        for mv in moves:
            child = result(s, mv)
            v = min(v, max_value(child, d - 1, alpha, beta))
            if v <= alpha:
                return v
            beta = min(beta, v)
        return v

    best_move = None
    alpha, beta = float('-inf'), float('inf')

    if current_player == 'X':
        best_val = float('-inf')
        moves = _ordered_actions(state, eval_fn) if use_move_ordering else sorted(actions(state))
        for mv in moves:
            child = result(state, mv)
            val = min_value(child, depth - 1, alpha, beta)
            if val > best_val or best_move is None:
                best_val = val
                best_move = mv
            alpha = max(alpha, best_val)
        return best_move, best_val
    else:
        best_val = float('inf')
        moves = _ordered_actions(state, eval_fn) if use_move_ordering else sorted(actions(state))
        for mv in moves:
            child = result(state, mv)
            val = max_value(child, depth - 1, alpha, beta)
            if val < best_val or best_move is None:
                best_val = val
                best_move = mv
            beta = min(beta, best_val)
        return best_move, best_val
