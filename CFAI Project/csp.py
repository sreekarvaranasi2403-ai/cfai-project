from typing import Tuple
from farm_grid import State

def check_constraints(state: State, water_used: int) -> Tuple[bool, str]:
    no_go_zones = [(0, 3), (1, 1), (2, 3), (4, 0)]
    
    if (state.row, state.col) in no_go_zones:
        return False, f"Notice: Position ({state.row}, {state.col}) is a restricted area."
        
    if water_used > 100:
        return False, f"Notice: Water requested ({water_used}L) goes over the 100L safety limit."
        
    return True, "Safe: Location and water limits are verified within normal rules."