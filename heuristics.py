import math
from flat_board_state import flat_board_state

def manhattan(a,b):
    return abs(a[0]-b[0]) + abs(a[1]-b[1])

def base_heuristic(_flat_board_state):
    max_distance = 0
    for hole in _flat_board_state.holes:
        min_distance = math.inf
        for cube in _flat_board_state.cubes:
            distance = manhattan(hole, cube)
            min_distance = min(min_distance, distance)
        max_distance = max(max_distance, min_distance)
    return max_distance

def advanced_heuristic(_flat_board_state):
    max_distance = 0
    for hole in _flat_board_state.holes:
        min_distance = math.inf
        for cube in _flat_board_state.cubes:
            distance = flat_board_state.dist[hole].get(cube, math.inf) 
            min_distance = min(min_distance, distance)
        max_distance = max(max_distance, min_distance)
    return max_distance

