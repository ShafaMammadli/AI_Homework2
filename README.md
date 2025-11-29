# Generalized Tic-Tac-Toe (m×m, k-in-a-row)

This project implements a generalized Tic-Tac-Toe game engine and an AI agent based on Minimax, Alpha–Beta pruning, depth-limited search, heuristic evaluation, and move ordering.

## Features

- Supports arbitrary board size m×m and win condition k-in-a-row.
- Game engine with legal move generation, state transitions, terminal detection, and winner evaluation.
- Full Minimax for 3×3 (k=3), guaranteeing optimal play.
- Alpha–Beta pruning with deterministic move selection.
- Depth-limited alpha–beta for larger boards (4×4, 5×5).
- Heuristic evaluation based on line analysis.
- Move ordering to improve pruning performance.
- Command-line human vs AI mode.
- Unit tests for engine and search correctness.

## Running the Game

```bash
python main.py
