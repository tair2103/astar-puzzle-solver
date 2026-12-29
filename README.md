# A* Puzzle Solver

A Python solver for a sliding-cubes puzzle, using the A* search algorithm with two different heuristics. Built as an assignment for an introduction to artificial intelligence course at Ben-Gurion University.

## The puzzle

The board has cubes, walls and holes. On every turn all the cubes move together, one cell up, down, left or right. A cube stays in place if a wall, the edge of the board or a blocked cube is in its way. A cube that reaches a hole fills it, and both disappear. The goal is to fill all the holes in as few moves as possible.

```
. . . . . . .
. C # . # C .
. # # . # # .
. . . . . . .
# # . # . # #
O # . . . # O
. . . # . . .
```

*`C` is a cube, `O` is a hole and `#` is a wall.*

## The heuristics

Both find the closest cube to each hole, and return the largest of these distances. Every hole needs at least one cube to reach it, and a cube moves one cell per turn, so the estimate is never higher than the real number of moves. This means A* always finds a shortest solution.

- **Base:** uses the Manhattan distance, which ignores walls.
- **Advanced:** uses the real distance around the walls. The distances are computed once per hole with a BFS, before the search starts.

On the board above:

| Heuristic | Moves | States expanded |
|---|---|---|
| Base | 17 | 390 |
| Advanced | 17 | 244 |

Both find a solution of the same length, but the advanced heuristic does less work.

## Running it

Requires Python 3, with no other packages:

```bash
python example.py
```

To try another board, edit `BOARD` in `example.py`.

## Files

| File | Contents |
|---|---|
| `search.py` | The A* algorithm, with a heap for the open set and dictionaries for finding duplicates |
| `flat_board_state.py` | The board, the movement rules and the BFS distances |
| `heuristics.py` | The two heuristics |
| `search_node.py` | A node in the search |
| `example.py` | A sample board that compares the heuristics |
