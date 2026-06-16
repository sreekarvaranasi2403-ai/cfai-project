import heapq
import time
from typing import List, Tuple, Optional, Set, Dict, Any
from farm_grid import State, FarmGrid

def heuristic(current: State, goal: State) -> int:
    return abs(current.row - goal.row) + abs(current.col - goal.col)

def astar(grid_obj: FarmGrid, start: State, goal: State) -> Tuple[Optional[List[Tuple[int, int]]], Dict[str, Any]]:
    start_time = time.perf_counter()
    
    priority_queue = []
    heapq.heappush(priority_queue, (0, 0, start, [(start.row, start.col)], 0))

    closed_set: Set[State] = set()
    counter, checked_cells = 0, 0
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    while priority_queue:
        f, _, current, path, g = heapq.heappop(priority_queue)

        if current == goal:
            return path, {
                "runtime_ms": (time.perf_counter() - start_time) * 1000,
                "checked_count": checked_cells,
                "steps": len(path)
            }

        if current in closed_set:
            continue
            
        closed_set.add(current)
        checked_cells += 1

        for dr, dc in directions:
            neighbor = State(current.row + dr, current.col + dc)
            
            if grid_obj.is_valid(neighbor) and neighbor not in closed_set:
                counter += 1
                total_cost = g + 1 + heuristic(neighbor, goal)
                heapq.heappush(priority_queue, (total_cost, counter, neighbor, path + [(neighbor.row, neighbor.col)], g + 1))

    return None, {"runtime_ms": (time.perf_counter() - start_time) * 1000, "checked_count": checked_cells}