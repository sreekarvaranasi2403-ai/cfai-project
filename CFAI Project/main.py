from farm_grid import FarmGrid, State
from astar import astar
from csp import check_constraints
from decision import make_decision
from probability import calculate_bayes_pest_risk, rain_prediction_probability

def main():
    farm = FarmGrid()
    start, goal = farm.get_start_goal()

    while True:
        print("\n--- ROBOT CONTROL INTERFACE ---")
        print("1. Show Farm Map")
        print("2. Calculate Best Path")
        print("3. Check Safety Rules")
        print("4. Check Sensor Diagnostics")
        print("5. Run Full Automatic Mission Simulation")
        print("6. Exit")
        print("-------------------------------")

        try:
            choice = int(input("\nEnter choice number (1-6): "))
        except ValueError:
            print("Please type a valid option number.")
            continue

        if choice == 1:
            farm.display_grid()

        elif choice == 2:
            print("\nCalculating path route...")
            path, logs = astar(farm, start, goal)
            
            if path:
                print(f"\nPath Found: {path}")
                print(f"Details: Time: {logs['runtime_ms']:.2f}ms | Checked: {logs['checked_count']} cells | Steps: {logs['steps']}")
            else:
                print("Error: Path is completely blocked.")

        elif choice == 3:
            try:
                r = int(input("Enter row number: "))
                c = int(input("Enter column number: "))
                w = int(input("Enter water level (Liters): "))
                
                valid, status = check_constraints(State(r, c), w)
                print(f"\nStatus Report: {status}")
            except ValueError:
                print("Please enter integers only.")

        elif choice == 4:
            try:
                prior = float(input("Enter background hazard probability (0.0 - 1.0): "))
                sens = float(input("Enter sensor true accuracy rate (0.0 - 1.0): "))
                fpr = float(input("Enter sensor false alert rate (0.0 - 1.0): "))
                
                risk = calculate_bayes_pest_risk(prior, sens, fpr)
                print(f"\nCalculated Risk Level: {risk * 100:.2f}%")
            except ValueError:
                print("Please type decimal values.")

        elif choice == 5:
            print("\n=========================================")
            print("   STARTING INTEGRATED MISSION RUN")
            print("=========================================")
            
            path, logs = astar(farm, start, goal)
            print(f"[Phase 1 Routing] Navigation path generated successfully over {logs.get('steps', 0)} steps.")

            valid, diagnostic_trace = check_constraints(State(goal.row, goal.col), 75)
            print(f"[Phase 2 Rules] Safety status: {diagnostic_trace}")

            rain_chance = rain_prediction_probability(75) 
            pest_threat = calculate_bayes_pest_risk(0.25, 0.90, 0.12)
            print(f"[Phase 3 Sensors] Rain Forecast: {rain_chance}% | True Pest Threat: {pest_threat*100:.1f}%")

            final_action = make_decision(soil_moisture=35, rain_probability=rain_chance, pest_risk_high=(pest_threat > 0.5))
            print(f"\n[Phase 4 Decision] Final System Command:\n-> {final_action}")
            print("=========================================")

        elif choice == 6:
            print("\nTurning off system connection channels. Goodbye.")
            break
            
        else:
            print("\nInvalid choice out of range. Pick 1 to 6.")

if __name__ == "__main__":
    main()