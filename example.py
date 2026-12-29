"""Solves a sample board with both heuristics and compares the work they do."""

from flat_board_state import flat_board_state
from heuristics import advanced_heuristic, base_heuristic
from search import get_gen_exp_count, search

# 0 = hole, 1 = floor, 2 = wall, 3 = cube
BOARD = [
    [1, 1, 1, 1, 1, 1, 1],
    [1, 3, 2, 1, 2, 3, 1],
    [1, 2, 2, 1, 2, 2, 1],
    [1, 1, 1, 1, 1, 1, 1],
    [2, 2, 1, 2, 1, 2, 2],
    [0, 2, 1, 1, 1, 2, 0],
    [1, 1, 1, 2, 1, 1, 1],
]

SYMBOLS = {0: "O", 1: ".", 2: "#", 3: "C"}


def show(state):
    for row in state.get_state_board():
        print(" ".join(SYMBOLS[cell] for cell in row))
    print()


if __name__ == "__main__":
    show(flat_board_state(BOARD))

    for heuristic in (base_heuristic, advanced_heuristic):
        path = search(flat_board_state(BOARD), heuristic)
        _, expanded = get_gen_exp_count()
        if path is None:
            print(f"{heuristic.__name__}: no solution")
        else:
            print(f"{heuristic.__name__}: {len(path) - 1} moves, {expanded} states expanded")
