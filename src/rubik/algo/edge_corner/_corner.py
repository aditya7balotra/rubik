from . import Algo
import numpy as np


class _Corner(Algo):
    """
    Handles corner solving logic for the Rubik's Cube.
    Provides methods to solve top and bottom corners, check corner positions,
    and fix twisted corners using conjugate and commutator moves.
    """

    def __init__(self, rubik):
        """
        Initialize with a Rubik cube instance and set up the swap_two_pairs move.
        """
        super().__init__(rubik)
        # Precomputed move sequence to swap two pairs of corners
        self.swap_two_pairs = self.rubik.conjugate(
            "F' MM' B U",
            self.rubik.commutator(
                "L D' L' R' D R L D' L'",
                "U U"
            )
        )

    def solve_corners(self):
        """
        Solve all corners of the cube (top, bottom, and fix twists).
        """
        self.solve_top()
        self.solve_bottom()
        self.corner_solve_twists()

    def corner_in_btw(self, c1, c2, c3, solved=True):
        """
        Find the common cubie label among three faces.

        Args:
            c1, c2, c3 (str): center cubie labels.
            solved (bool): If True, use solved state; else use current state.

        Returns:
            str or None: The common cubie label if found.
        """
        state = self.rubik.label_cubies if solved else self.rubik.config_to_array()
        commons = np.intersect1d(
            np.intersect1d(
                state[np.where(state == c1)[0][0]],
                state[np.where(state == c2)[0][0]]
            ),
            state[np.where(state == c3)[0][0]]
        )
        if len(commons) != 0:
            return commons[0]

    def are_corner_solved(self):
        """
        Check if all corners are solved (in their correct positions).

        Returns:
            bool: True if all corners are solved, False otherwise.
        """
        front, right, back, left, bottom, top = self.rubik.config_to_array()[[0, 1, 2, 3, 4, 5], 1, 1]
        corner_pairs = [
            (top, front, right),
            (top, front, left),
            (top, left, back),
            (top, right, back),
            (bottom, front, right),
            (bottom, front, left),
            (bottom, left, back),
            (bottom, right, back)
        ]
        # Compare solved and current state for each corner
        return all([self.corner_in_btw(*i) == self.corner_in_btw(*i, solved=False) for i in corner_pairs])

    def pos_corner(self, crn):
        """
        Find the index of a corner cubie in the current configuration.

        Args:
            crn (str): Cubie label.

        Returns:
            int: Index of the corner position (0-7).
        """
        front, right, back, left, bottom, top = self.rubik.config_to_array()[[0, 1, 2, 3, 4, 5], 1, 1]
        corner_pairs = [
            (top, front, right),
            (top, front, left),
            (top, left, back),
            (top, right, back),
            (bottom, front, right),
            (bottom, front, left),
            (bottom, left, back),
            (bottom, right, back)
        ]
        for i in range(8):
            c1, c2, c3 = corner_pairs[i]
            if self.corner_in_btw(c1, c2, c3, solved=False) == crn:
                return i

    def solve_top(self):
        """
        Solve the top layer corners by positioning them correctly.
        Uses conjugate moves based on the current position of the target corner.
        """
        for _ in range(4):
            self.rubik.moves("U MH D'")
            front, right, top = self.rubik.config_to_array()[[0, 1, 5], 1, 1]
            pos_correct_cornie = self.pos_corner(self.corner_in_btw(top, front, right))
            if pos_correct_cornie == 0:
                continue

            # Mapping from position index to conjugate move
            _conjugate_moves = {
                1: "L' B' D",
                2: "B' D",
                3: None,
                4: "D B",
                5: "D D B",
                6: "D' B",
                7: "B"
            }

            conj = _conjugate_moves[pos_correct_cornie]
            if conj:
                move = self.rubik.conjugate(
                    conj,
                    self.swap_two_pairs
                )
                self.rubik.moves(move)
            else:
                self.rubik.moves(self.swap_two_pairs)

    def solve_bottom(self):
        """
        Solve the bottom layer corners by positioning them correctly.
        Uses conjugate and commutator moves based on the current state.
        """
        def is_any_right():
            """
            Check if any bottom corner is already solved.

            Returns:
                int or None: Index of the solved corner, or None if none are solved.
            """
            front, right, back, left, bottom = self.rubik.config_to_array()[[0, 1, 2, 3, 4], 1, 1]
            cornies = [
                (bottom, right, back),
                (bottom, left, back),
                (bottom, left, front),
                (bottom, right, front)
            ]
            for i in range(4):
                if self.corner_in_btw(*cornies[i]) == self.corner_in_btw(*cornies[i], solved=False):
                    return i

        def swap_case():
            """
            Find the position of the cubie that should be at (bottom, front, right).

            Returns:
                tuple: (row, col) position in the bottom face.
            """
            front, right, back, left, bottom = self.rubik.config_to_array()[[0, 1, 2, 3, 4], 1, 1]
            supposed_cubi_there = self.corner_in_btw(bottom, front, right)
            pos = np.where(self.rubik.config_to_array()[4] == supposed_cubi_there)
            return pos[0][0], pos[1][0]

        while not self.are_corner_solved():
            right_cor = is_any_right()
            if right_cor is not None:
                # Mapping from solved corner index to move sequence
                _mappings = [
                    "L' L' R",
                    "D' L' L' R",
                    "D' D' L' L' R",
                    "D L' L' R"
                ]
                self.rubik.moves(
                    self.rubik.conjugate(
                        _mappings[right_cor],
                        self.rubik.commutator(
                            "L D' L' R' D R L D' L'",
                            "U'"
                        )
                    )
                )
            else:
                # Mapping from position to move sequence for unsolved cases
                _mappings = [
                    [0, 2, "D' F F B' B'"],
                    [0, 0, "L' U MV R B MV' R' F F B' B'"],
                    [2, 0, "F F B' B'"],
                ]
                a, b = swap_case()
                for i in _mappings:
                    if [a, b] == i[:2]:
                        self.rubik.moves(
                            self.rubik.conjugate(
                                i[-1],
                                self.rubik.commutator(
                                    "L D' L' R' D R L D' L'",
                                    "U U"
                                )
                            )
                        )
                        break

    def corner_is_twisted(self, cornie):
        """
        Check if a given corner cubie is twisted (incorrect orientation).

        Args:
            cornie (str): Corner cubie label.

        Returns:
            bool: True if twisted, False otherwise.
        """
        _mapping = [
            [1, 4, 5, 6, "ct"],
            [2, 3, 7, 8, "cd"]
        ]
        for i in _mapping:
            if int(cornie[1:]) in i[:4]:
                center_pos = np.where(self.rubik.config_to_array() == i[-1])[0][0]
                if cornie + "a" in self.rubik.config_to_array(sublabel=True)[center_pos]:
                    return False
                break
        return True

    def corner_solve_twists(self):
        """
        Fix twisted corners using conjugate and commutator moves.
        Iterates through specific corner positions and applies moves until oriented.
        """
        _conjugate_cornie = [
            [5, 0, 2, None],
            [5, 0, 0, "B'"],
            [5, 2, 0, "L' B'"],
            [1, 2, 0, "B"],
            [2, 2, 0, "B' B'"],
            [0, 2, 0, "D' B' B'"],
            [0, 2, 2, "D B"]
        ]

        for i in _conjugate_cornie:
            cornie = self.rubik.config_to_array()[*i[:3]]
            while self.corner_is_twisted(cornie):
                if i[-1]:
                    self.rubik.moves(
                        self.rubik.conjugate(
                            i[-1],
                            self.rubik.commutator(
                                "R' D R D' R' D R",
                                "U"
                            )
                        )
                    )
                else:
                    self.rubik.moves(
                        self.rubik.commutator(
                            "R' D R D' R' D R",
                            "U"
                        )
                    )