from ...cube.cube import Rubik
import random

def gen_data(rows=1000, features_path="inverse_features.txt", sol_path="inverse_sol.txt"):
    """
    Generate training data for inverse solving.

    For each sample:
        - Scrambles the cube with a random number of moves.
        - Records the scramble sequence (features).
        - Computes the inverse of the scramble sequence as the solution.
        - Saves both the scramble sticker states and solution to respective files.

    Args:
        rows (int): Number of samples to generate.
        features_path (str): Path to save features.
        sol_path (str): Path to save solution moves.
    """
    cube = Rubik()
    with open(features_path, "w") as features_file:
        with open(sol_path, "w") as sol_file:
            for _ in range(rows):
                # Show progress in percentage
                print(f"Progress: {int(_/rows * 100)} %", end="\r")
                rand = random.randint(20, 100)  # Random scramble length
                cube.scramble(n=rand)
                # the sticker states after scrambling
                features= ",".join(cube.cubies.flatten().tolist())
                pre_moves = cube.moves_data  # Scramble sequence
                
                sol_moves = cube.move_inverse(pre_moves)  # Inverse solution

                # Save the stickers state (features)
                features_file.write(features + "\n")
                # Save the solution moves
                sol_file.write(sol_moves + "\n")

                cube.reset()  # Reset cube for next sample

if __name__ == "__main__":
    gen_data(rows=100000)