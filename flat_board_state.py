import collections
# you can add global params
WALLS = frozenset()
ROWS = 0
COLS = 0

def compute_distance(hole):
    dist = {hole: 0}
    queue = collections.deque([hole])
    while(queue):
        curr = queue.popleft()
        r,c = curr
        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nr, nc = r + dr, c + dc
            if (nr,nc) not in WALLS and 0 <= nr < ROWS and 0 <= nc < COLS and (nr,nc) not in dist:
                dist[(nr,nc)] = dist[curr] + 1
                queue.append((nr,nc))
    return dist    

class flat_board_state:
    dist = {}
    def __init__(self, instance_map=None, cubes=None, holes=None, *args, **kwargs):
        # you can use the init function for several purposes
        global WALLS, ROWS, COLS

        if instance_map is not None:
                
            ROWS = len(instance_map)
            COLS = len(instance_map[0])

            cubesSet = set()
            holesSet = set()
            wallsSet = set()
            
            for i in range(ROWS):
                for j in range(COLS):
                    if instance_map[i][j] == 0:
                        holesSet.add((i, j))
                    elif instance_map[i][j] == 2:
                        wallsSet.add((i, j))
                    elif instance_map[i][j] == 3:
                        cubesSet.add((i, j))

            WALLS = frozenset(wallsSet)
            self.cubes = frozenset(cubesSet)
            self.holes = frozenset(holesSet)

            flat_board_state.dist = {}
            for hole in self.holes:
                flat_board_state.dist[hole] = compute_distance(hole)

        else:
            self.cubes = frozenset(cubes)
            self.holes = frozenset(holes)


    @staticmethod
    def is_goal_state(_flat_board_state):
        return len(_flat_board_state.holes) == 0

    def _move(self, di, dj):
        new_holes = set(self.holes)
        new_cubes = set()

        # order the cubes based on the direction of movement
        ordered = sorted(self.cubes, key=lambda cube: cube[0]*di + cube[1]*dj, reverse=True)

        for (r, c) in ordered:
            target = (r + di, c + dj)
            if not (0 <= target[0] < ROWS and 0 <= target[1] < COLS):
                new_cubes.add((r, c))
            else:
                if target in WALLS or target in new_cubes:  
                    new_cubes.add((r, c))
                else:
                    if target in self.holes:  
                        new_holes.remove(target)
                    else:
                        new_cubes.add(target)

        return new_cubes, new_holes
    
    def get_neighbors(self):
        neighbors = []
        for di, dj in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            new_cubes, new_holes = self._move(di, dj)
            neighbors.append((flat_board_state(cubes=new_cubes, holes=new_holes), 1))
        return neighbors

    def __hash__(self):
        return hash((self.cubes, self.holes))
    
    def __eq__(self, other):
        if not isinstance(other, flat_board_state):
            return False
        return self.cubes == other.cubes and self.holes == other.holes

    def get_state_board(self):
        board = [[1 for _ in range(COLS)] for _ in range(ROWS)]
        for i in range(ROWS):
            for j in range(COLS):
                if (i, j) in WALLS:
                    board[i][j] = 2
                elif (i, j) in self.cubes:
                    board[i][j] = 3
                elif (i, j) in self.holes:
                    board[i][j] = 0
        return board

    def get_state_str(self):
        return str(self.get_state_board())

    # you can add helper functions
