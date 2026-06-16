from dataclasses import dataclass
from typing import List, Tuple, Optional

@dataclass(frozen=True)
class State:
    row: int
    col: int

class FarmGrid:
    def __init__(self):
        self.grid: List[List[str]] = [
            ['S', '.', '.', 'X', '.'],
            ['.', 'X', '.', '.', '.'],
            ['.', '.', 'C', 'X', '.'],
            ['.', '.', '.', '.', '.'],
            ['X', '.', '.', 'C', 'G']
        ]
        self.rows = len(self.grid)
        self.cols = len(self.grid[0])

    def display_grid(self) -> None:
        print("\n--- Farm Map ---")
        for row in self.grid:
            print("  " + "  ".join(row))
        print("----------------")

    def get_start_goal(self) -> Tuple[Optional[State], Optional[State]]:
        start, goal = None, None
        
        for i in range(self.rows):
            for j in range(self.cols):
                if self.grid[i][j] == 'S':
                    start = State(i, j)
                elif self.grid[i][j] == 'G':
                    goal = State(i, j)
                    
        return start, goal

    def is_valid(self, state: State) -> bool:
        return (0 <= state.row < self.rows and 
                0 <= state.col < self.cols and 
                self.grid[state.row][state.col] != 'X')