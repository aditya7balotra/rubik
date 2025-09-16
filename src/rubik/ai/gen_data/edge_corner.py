from ...algo.edge_corner import CornerEdge
from ...cube.cube import Rubik
import random


def gen_data(rows=1000, features_file_path="edge_corner_features.txt", sol_file_path="edge_corner_solutions.txt"):
    """
    Generate training data for edge-corner solving algorithms.

    For each sample:
        - Scrambles the cube with a random number of moves.
        - Records the stickers state (features).
        - Solves the cube using CornerEdge and records the solution moves.
        - Saves both the scramble and solution to respective files.

    Args:
        rows (int): Number of samples to generate.
        features_file_path (str): Path to save the features.
        sol_file_path (str): Path to save solution moves.
    """
    cube = Rubik()
    sol = CornerEdge(cube)
    with open(features_file_path, "w") as features_file:
        with open(sol_file_path, "w") as sol_file:
            for _ in range(rows):
                print(f"Progress: {int(_/rows*100)} %", end="\r")
                rand = random.randint(20, 100)  # Random scramble length
                cube.scramble(n=rand)
                # get the stickers states after scrambling
                features= ",".join(cube.cubies.flatten().tolist())
                pre_moves = cube.moves_data  # Scramble sequence
                sol.solve()  # Solve the cube
                # Extract only the solution moves (moves after scramble)
                solution_moves = " ".join(cube.moves_data.split()[len(pre_moves.split()):])

                # Save the stickers state
                features_file.write(features + "\n")
                
                # Save the solution moves
                sol_file.write(solution_moves + "\n")
                
                cube.reset()  # Reset cube for next sample

if __name__ == "__main__":
    gen_data(rows=100000)