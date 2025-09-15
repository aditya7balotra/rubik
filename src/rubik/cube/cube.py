from . import _CubieLabel, _CubeSubLabel
import numpy as np
import random

class Rubik(_CubieLabel, _CubeSubLabel):
    """
    Main Rubik's Cube class.
    Inherits cubie labeling and sub-labeling logic.
    Handles cube state, moves, scrambling, and utility functions.
    """

    def __init__(self, colors=["white", "blue", "yellow", "green", "red", "orange"]):
        """
        Initialize the Rubik's Cube with default or custom colors.
        Sets up move history and rotation shortcuts.
        """
        super().__init__()
        self._moves_data = []  # Stores the history of moves applied
        self.colors = colors   # List of colors for each face

        # Predefined rotation sequences
        self.rotate_left = "F' MM' B"
        self.rotate_up = "R MV L'"

    @property
    def moves_data(self):
        """
        Returns the move history as a space-separated string.
        """
        return " ".join(self._moves_data)
    

    @property
    def is_solved(self):
        """
        Checks if the cube is solved (all stickers on each face are the same).
        Returns:
            bool: True if solved, False otherwise.
        """
        for i in self.cubies:
            if not np.all([j for j in i == i[1, 1]]):
                return False
        return True

    def config_to_array(self, sublabel=False):
        """
        Gives the 3D array representation of the current cube configuration.
        Considers orientation based on sublabel bool.

        Args:
            sublabel (bool): If True, use sub-labels; else use main labels.

        Returns:
            np.ndarray: Array representation of the cube's current state.
        """
        if sublabel:
            to_return = self.sl_cubies.copy()
            if self.sl_config:
                for i in self.sl_config:
                    lgth = len(i)
                    for j in range(lgth):
                        pos = np.where(self.sl_cubies == i[j])
                        to_return[pos] = i[(j + 1) % lgth]
        else:
            to_return = self.label_cubies.copy()
            if self.label_config:
                for i in self.label_config:
                    lght = len(i)
                    for j in range(lght):
                        pos = np.where(self.label_cubies == i[j])
                        to_return[pos] = i[(j + 1) % lght]
        
        return to_return

    def get_pos(self, elm, layer, sublabel=False):
        """
        Get the position of a cubie or sub-cubie in a given layer.

        Args:
            elm (str): The label or sub-label to find.
            layer (int): The layer index.
            sublabel (bool): If True, use sub-labels.

        Returns:
            tuple: (layer, row, col) or (row, col) depending on sublabel.
        """
        if sublabel:
            layer, row, col = np.where(
                self.config_to_cubies()[layer] == elm
            )
            return layer[0], row[0], col[0]
        else:
            row, col = np.where(
                self.config_to_array()[layer] == elm
            )
            return row[0], col[0]
        
    def move_to_cycle(self, M, sublabel=False):
        """
        Convert a move sequence to its cycle representation.

        Args:
            M (str): Space-separated move sequence.
            sublabel (bool): If True, use sub-label cycles.

        Returns:
            list: Cycle representation of the moves.
        """
        M = M.split()
        return self.sl_move_to_cycle(M) if sublabel else self.l_move_to_cycle(M)

    def moves(self, moves, times=1):
        """
        Apply a sequence of moves to the cube.

        Args:
            moves (str): Space-separated move sequence.
            times (int): Number of times to apply the sequence.
        """
        moves = moves.split()
        self._moves_data.extend(moves)
        self.l_moves(moves, times)
        self.sl_moves(moves, times)

    def reset(self):
        """
        Reset the cube to its initial state.
        Clears move history and resets label configurations.
        """
        self.label_config = None
        self.sl_config = None
        self._moves_data = []

    @property
    def cubies(self):
        """
        Returns the current color configuration of the cube.

        Returns:
            np.ndarray: Array of colors for each cubie.
        """
        color_cubies = self.config_to_array(sublabel=True).copy().flatten()
        for ind, i in enumerate(self.sl_cubies):
            for j in i.flatten():
                color_cubies = np.where(
                    color_cubies == j,
                    self.colors[ind],
                    color_cubies
                )
        return color_cubies.reshape(self.sl_cubies.shape)
    
    def scramble(self, n=20):
        """
        Scramble the cube with a random sequence of moves.

        Args:
            n (int): Number of random moves to apply.
        """
        moves = [
            "R", "R'", "L", "L'", "U", "U'", "D", "D'",
            "F", "F'", "B", "B'", "MH", "MH'", "MV", "MV'", "MM", "MM'"
        ]
        scram = " ".join(random.choices(moves, k=n))
        self.moves(scram)

    def move_inverse(self, M):
        """
        Get the inverse of a move sequence.

        Args:
            M (str): Space-separated move sequence.

        Returns:
            str: Inverse move sequence.
        """
        M = M.split()
        M = M[::-1]
        for ind, i in enumerate(M):
            if "'" in i:
                M[ind] = i.replace("'", "")
            else:
                M[ind] = i + "'"
        return " ".join(M)

    def commutator(self, M, N):
        """
        Compute the commutator of two move sequences.

        Args:
            M (str): First move sequence.
            N (str): Second move sequence.

        Returns:
            str: Commutator sequence.
        """
        return f"{M} {N} {self.move_inverse(M)} {self.move_inverse(N)}"

    def conjugate(self, M, N):
        """
        Compute the conjugate of a move sequence.

        Args:
            M (str): First move sequence.
            N (str): Second move sequence.

        Returns:
            str: Conjugate sequence.
        """
        return f"{M} {N} {self.move_inverse(M)}"

if __name__ == "__main__":
    pass
