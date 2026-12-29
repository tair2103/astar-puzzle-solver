import time

from search import search, get_gen_exp_count
from heuristics import *
from flat_board_state import *



if __name__ == '__main__':

    board = [[3, 3, 0], [2, 2, 1], [0,1,1]]

    start_state = flat_board_state(board)

    start_time = time.time()
    search_result = search(start_state, advanced_heuristic)
    end_time = time.time() - start_time

    print(end_time)
    # solution cost
    print(search_result[-1].g)
    print(get_gen_exp_count())

    RUN_TESTS = False
    if RUN_TESTS:
        #region Test get_state_board function

        other_board = start_state.get_state_board()
        if other_board == board:
            print("get_state_board works correctly")
        else:
            print("get_state_board does not work correctly")
            print(other_board)
            print(board)

        #endregion
        #region Test eq & hash functions

        a = flat_board_state(cubes={(0, 0)}, holes={(1, 1)})
        b = flat_board_state(cubes={(0, 0)}, holes={(1, 1)})
        c = flat_board_state(cubes={(0, 1)}, holes={(1, 1)})

        if a == b and not a == c and hash(a) == hash(b) and len({a, b, c}) == 2:
            print("eq & hash functions work correctly")
        else:
            print("eq & hash functions do not work correctly")
            print(a == b)               #True
            print(a == c)               #False
            print(hash(a) == hash(b))   #True
            print(len({a, b, c}))       #2

        #endregion
        #region Test get neighbors function

        neighbors = start_state.get_neighbors()

        expected_boards = [
            [[3, 3, 0], [2, 2, 1], [0, 1, 1]],   # up
            [[3, 3, 0], [2, 2, 1], [0, 1, 1]],   # down
            [[3, 3, 0], [2, 2, 1], [0, 1, 1]],   # left
            [[1, 3, 1], [2, 2, 1], [0, 1, 1]],   # right
        ]
        directions = ["up", "down", "left", "right"]

        if len(neighbors) == 4 and all(cost == 1 for _, cost in neighbors) \
                and all(neighbors[k][0].get_state_board() == expected_boards[k] for k in range(4)):
            print("get_neighbors works correctly")
        else:
            print("get_neighbors does not work correctly")
            print("number of neighbors:", len(neighbors), "(expected 4)")
            for k, (state, cost) in enumerate(neighbors):
                print(directions[k], "cost:", cost)
                print("  got:     ", state.get_state_board())
                print("  expected:", expected_boards[k])

        # the original state must not change
        if start_state.get_state_board() == board:
            print("start state was not modified")
        else:
            print("start state was modified!")   

        #endregion
        #region Test search function (heuristic = 0)

        def zero_heuristic(_state):
            return 0

        search_result = search(start_state, zero_heuristic)

        if search_result is not None and search_result[-1].g == 6:
            print("search works correctly")
        else:
            print("search does not work correctly")
            print("result is None:", search_result is None)
            if search_result is not None:
                print("cost:", search_result[-1].g, "(expected 6)")

        #endregion
        #region Test base_heuristic

        base_result = search(start_state, base_heuristic)

        if base_result is not None and base_result[-1].g == 6:
            print("base_heuristic works correctly")
            print("generated, expanded:", get_gen_exp_count())   # עם 0 היה (7, 7)
        else:
            print("base_heuristic does not work correctly")
            print("result is None:", base_result is None)
            if base_result is not None:
                print("cost:", base_result[-1].g, "(expected 6)")

        #endregion
        #region Test compute_distance (BFS)

        big_board = [[2, 2, 2, 2, 2, 2],
                    [2, 3, 1, 2, 0, 2],
                    [2, 1, 1, 2, 1, 2],
                    [2, 1, 1, 1, 1, 2],
                    [2, 3, 1, 2, 0, 2],
                    [2, 2, 2, 2, 2, 2]]
        big_state = flat_board_state(big_board)

        d = flat_board_state.dist
        if (len(d) == 2
                and d[(1, 4)][(1, 4)] == 0
                and d[(1, 4)][(2, 4)] == 1
                and d[(1, 4)][(1, 1)] == 7
                and d[(4, 4)][(4, 1)] == 5
                and (1, 3) not in d[(1, 4)]):
            print("compute_distance works correctly")
        else:
            print("compute_distance does not work correctly")
            print("number of holes:", len(d), "(expected 2)")
            print("dist (1,4)->(1,1):", d[(1, 4)].get((1, 1)), "(expected 7)")
            print("dist (4,4)->(4,1):", d[(4, 4)].get((4, 1)), "(expected 5)")

        #endregion
        #region Test heuristics comparison (big board)

        big_board = [[2, 2, 2, 2, 2, 2],
                    [2, 3, 1, 2, 0, 2],
                    [2, 1, 1, 2, 1, 2],
                    [2, 1, 1, 1, 1, 2],
                    [2, 3, 1, 2, 0, 2],
                    [2, 2, 2, 2, 2, 2]]
        big_state = flat_board_state(big_board)

        results = {}
        for name, h in [("zero", lambda s: 0), ("base", base_heuristic), ("advanced", advanced_heuristic)]:
            res = search(big_state, h)
            results[name] = (res[-1].g, get_gen_exp_count())

        costs = {v[0] for v in results.values()}
        if len(costs) == 1:
            print("all heuristics return the same cost: works correctly")
        else:
            print("heuristics return different costs: not admissible!")
        for name, (cost, gen_exp) in results.items():
            print(name, "cost:", cost, "generated, expanded:", gen_exp)
        #endregion
        #region Test heuristics comparison (time, 8x8)
        
        board8 = [[2, 2, 2, 2, 2, 2, 2, 2],
                [2, 3, 1, 2, 1, 1, 0, 2],
                [2, 1, 1, 2, 1, 2, 1, 2],
                [2, 1, 2, 1, 1, 2, 1, 2],
                [2, 3, 1, 1, 2, 1, 0, 2],
                [2, 1, 2, 1, 1, 1, 1, 2],
                [2, 3, 1, 2, 1, 1, 0, 2],
                [2, 2, 2, 2, 2, 2, 2, 2]]
        state8 = flat_board_state(board8)

        results = {}
        for name, h in [("zero", lambda s: 0), ("base", base_heuristic), ("advanced", advanced_heuristic)]:
            t = time.time()
            res = search(state8, h)
            elapsed = time.time() - t
            if res is None:
                print(name, "found no solution (board may be unsolvable)")
                continue
            results[name] = (res[-1].g, get_gen_exp_count(), elapsed)

        if len({v[0] for v in results.values()}) == 1:
            print("all heuristics return the same cost: works correctly")
        else:
            print("heuristics return different costs: not admissible!")
        for name, (cost, gen_exp, elapsed) in results.items():
            print(name, "cost:", cost, "generated, expanded:", gen_exp, "time:", round(elapsed, 4))

        #endregion
        #region Test edge case: rectangular board

        rect_board = [[2, 2, 2, 2, 2, 2],
                    [2, 3, 1, 0, 1, 2],
                    [2, 1, 1, 1, 1, 2],
                    [2, 2, 2, 2, 2, 2]]
        rect_state = flat_board_state(rect_board)
        rect_result = search(rect_state, advanced_heuristic)

        if (rect_state.get_state_board() == rect_board
                and rect_result is not None
                and rect_result[-1].g == 2):
            print("rectangular board works correctly")
        else:
            print("rectangular board does not work correctly")
            print("board:", rect_state.get_state_board())
            print("expected:", rect_board)
            print("cost:", None if rect_result is None else rect_result[-1].g, "(expected 2)")

        #endregion 
        #region Test edge case: unsolvable board

        unsolvable_board = [[2, 2, 2, 2, 2],
                            [2, 3, 1, 2, 0],
                            [2, 2, 2, 2, 2]]
        unsolvable_state = flat_board_state(unsolvable_board)

        ok = True
        for name, h in [("zero", lambda s: 0), ("base", base_heuristic), ("advanced", advanced_heuristic)]:
            if search(unsolvable_state, h) is not None:
                ok = False
                print(name, "returned a solution for an unsolvable board")

        if ok:
            print("unsolvable board works correctly")
        else:
            print("unsolvable board does not work correctly")

        #endregion
        #region Test edge case: start state is already a goal state

        goal_board = [[2, 2, 2],
                    [2, 1, 2],
                    [2, 2, 2]]
        goal_state = flat_board_state(goal_board)
        goal_result = search(goal_state, advanced_heuristic)

        if (goal_result is not None
                and len(goal_result) == 1
                and goal_result[-1].g == 0):
            print("start state is already a goal state works correctly")
        else:
            print("start state is already a goal state does not work correctly")
            print("result:", goal_result)

        #endregion 