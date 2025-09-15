from . import cycle
import numpy as np

class _CubieLabel:
    """
    Handles labeling and cycle representations for Rubik's Cube cubies.
    Provides mapping for moves and their corresponding cycles.
    """

    def __init__(self):
        """
        Initialize the cubie labels and mapping for generator moves.
        """
        super().__init__()
        self.label_config = None
        # 3D array representing cubie labels for each face of the cube 
        # not cosidering orientations
        self.label_cubies = np.array([
            # front face
            [["c6", "e10", "c1"],
             ["e11", "cf", "e1"],
             ["c8", "e7", "c2"]],

            # right face
            [["c4", "e2", "c1"],
             ["e9", "cr", "e1"],
             ["c3", "e8", "c2"]],

            # back face
            [["c5", "e3", "c4"],
             ["e5", "cb", "e9"],
             ["c7", "e12", "c3"]],

            # left face
            [["c5", "e4", "c6"],
             ["e5", "cl", "e11"],
             ["c7", "e6", "c8"]],
            
            # down face
            [["c7", "e12", "c3"],
             ["e6", "cd", "e8"],
             ["c8", "e7", "c2"]],

            # top face
            [["c5", "e3", "c4"],
             ["e4", "ct", "e2"],
             ["c6", "e10", "c1"]]
        ],
        dtype= str
        )
        self.l_mapping= {
            "R": self.l_cycle_r,
            "L": self.l_cycle_l,
            "U": self.l_cycle_u,
            "D": self.l_cycle_d,
            "F": self.l_cycle_f,
            "B": self.l_cycle_b,
            "R'": self.l_cycle_r_not,
            "L'": self.l_cycle_l_not,
            "U'": self.l_cycle_u_not,
            "D'": self.l_cycle_d_not,
            "F'": self.l_cycle_f_not,
            "B'": self.l_cycle_b_not,
            "MV": self.l_cycle_mv,
            "MV'": self.l_cycle_mv_not,
            "MH": self.l_cycle_mh,
            "MH'": self.l_cycle_mh_not,
            "MM": self.l_cycle_mm,
            "MM'": self.l_cycle_mm_not
        }

    def l_moves(self, moves, times= 1):
        """
        Apply a sequence of moves to the label configuration.

        Args:
            moves (list): List of move notations (e.g., ["R", "U'"]).
            times (int): Number of times to apply the sequence.

        Returns:
            Updated label configuration after applying moves.
        """
        for _ in range(times):
            if self.label_config:
                self.label_config = cycle.cycle_product(
                    self.label_config, *[self.l_mapping[move] for move in moves]
                )
            else:
                self.label_config = cycle.cycle_product(
                    *[self.l_mapping[move] for move in moves]
                )
        return self.label_config
    
    def l_move_to_cycle(self, M):
        """
        Convert a sequence of moves to their combined cycle representation.

        Args:
            M (list): List of move notations.

        Returns:
            Combined cycle representation.
        """
        return cycle.cycle_product(*[self.l_mapping[move] for move in M])

    # --- Cycle representations for generator moves ---

    @property
    def l_cycle_r(self):
        """Cycle for R (right face clockwise) move."""
        return [
            ("c1", "c2", "c3", "c4"),
            ("e1", "e8", "e9", "e2")
        ]

    @property
    def l_cycle_r_not(self):
        """Cycle for R' (right face counter-clockwise) move."""
        return [
            ("c4", "c3", "c2", "c1"),
            ("e2", "e9", "e8", "e1")
        ]

    @property
    def l_cycle_u(self):
        return [
            ("c4", "c5", "c6", "c1"),
            ("e2", "e3", "e4", "e10")
        ]
    
    @property
    def l_cycle_u_not(self):
        """Cycle for U' (up face counter-clockwise) move."""
        return [
            ("c1", "c6", "c5", "c4"),
            ("e10", "e4", "e3", "e2")
        ]

    @property
    def l_cycle_l(self):
        """Cycle for L (left face clockwise) move."""
        return [
            ("c5", "c7", "c8", "c6"),
            ("e4", "e5", "e6", "e11")
        ]
    
    @property
    def l_cycle_l_not(self):
        """Cycle for L' (left face counter-clockwise) move."""
        return [
            ("c6", "c8", "c7", "c5"),
            ("e11", "e6", "e5", "e4")
        ]

    @property
    def l_cycle_d(self):
        """Cycle for D (down face clockwise) move."""
        return [
            ("c2", "c8", "c7", "c3"),
            ("e6", "e12", "e8", "e7")
        ]
    
    @property
    def l_cycle_d_not(self):
        """Cycle for D' (down face counter-clockwise) move."""
        return [
            ("c3", "c7", "c8", "c2"),
            ("e7", "e8", "e12", "e6")
        ]
    
    @property
    def l_cycle_f(self):
        """Cycle for F (front face clockwise) move."""
        return [
            ("c1", "c6", "c8", "c2"),
            ("e1", "e10", "e11", "e7")
        ]
    
    @property
    def l_cycle_f_not(self):
        """Cycle for F' (front face counter-clockwise) move."""
        # Reverse each tuple in the F cycle
        return [
            i[::-1] for i in self.l_cycle_f 
        ]

    @property
    def l_cycle_b(self):
        """Cycle for B (back face clockwise) move."""
        return [
            ("c4", "c3", "c7", "c5"),
            ("e9", "e12", "e5", "e3")
        ]
    
    @property
    def l_cycle_b_not(self):
        """Cycle for B' (back face counter-clockwise) move."""
        # Reverse each tuple in the B cycle
        return [
            i[::-1] for i in self.l_cycle_b
        ]
    
    @property
    def l_cycle_mv(self):
        """Cycle for MV (vertical middle slice) move."""
        return [
            ("e3", "e10", "e7", "e12"),
            ("cf", "cd", "cb", "ct")
        ]

    @property
    def l_cycle_mv_not(self):
        """Cycle for MV' (vertical middle slice counter-clockwise) move."""
        return [
            ("e12", "e7", "e10", "e3"),
            ("ct", "cb", "cd", "cf")
        ]
    
    @property
    def l_cycle_mh(self):
        """Cycle for MH (horizontal middle slice) move."""
        return [
            ("e5", "e11", "e1", "e9"),
            ("cf", "cr", "cb", "cl")
        ]

    @property
    def l_cycle_mh_not(self):
        """Cycle for MH' (horizontal middle slice counter-clockwise) move."""
        return [
            ("e9", "e1", "e11", "e5"),
            ("cl", "cb", "cr", "cf")
        ]

    @property
    def l_cycle_mm(self):
        """Cycle for MM (middle slice perpendicular to down face) move."""
        return [
            ("e2", "e4", "e6", "e8"),
            ("ct", "cl", "cd", "cr")
        ]

    @property
    def l_cycle_mm_not(self):
        """Cycle for MM' (middle slice perpendicular to down face counter-clockwise) move."""
        return [
            ("e8", "e6", "e4", "e2"),
            ("cr", "cd", "cl", "ct")
        ]


