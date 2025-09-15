from . import cycle
import numpy as np

class _CubeSubLabel:
    """
    Handles sub-labeling and cycle representations for Rubik's Cube cubies.
    Provides mapping for moves and their corresponding cycles, with more granular labels.
    """

    def __init__(self):
        """
        Initialize the sub-labels and mapping for generator moves.
        """
        super().__init__()
        self.sl_config = None
        # 3D array representing sub-labels for each face of the cube
        # considering orientations
        self.sl_cubies = np.array([
            # front face
            [["c6b", "e10b", "c1b"],
             ["e11a", "cf", "e1a"],
             ["c8b", "e7b", "c2b"]],

            # right face
            [["c4c", "e2b", "c1c"],
             ["e9b", "cr", "e1b"],
             ["c3c", "e8b", "c2c"]],

            # back face
            [["c5b", "e3b", "c4b"],
             ["e5a", "cb", "e9a"],
             ["c7b", "e12b", "c3b"]],

            # left face
            [["c5c", "e4b", "c6c"],
             ["e5b", "cl", "e11b"],
             ["c7c", "e6b", "c8c"]],
            
            # down face
            [["c7a", "e12a", "c3a"],
             ["e6a", "cd", "e8a"],
             ["c8a", "e7a", "c2a"]],

            # top face
            [["c5a", "e3a", "c4a"],
             ["e4a", "ct", "e2a"],
             ["c6a", "e10a", "c1a"]]
        ],
        dtype= str
        )
        # Mapping move notation to their corresponding cycles
        self.sl_mapping = {
            "R": self.sl_cycle_r,
            "L": self.sl_cycle_l,
            "U": self.sl_cycle_u,
            "D": self.sl_cycle_d,
            "F": self.sl_cycle_f,
            "B": self.sl_cycle_b,
            "R'": self.sl_cycle_r_not,
            "L'": self.sl_cycle_l_not,
            "U'": self.sl_cycle_u_not,
            "D'": self.sl_cycle_d_not,
            "F'": self.sl_cycle_f_not,
            "B'": self.sl_cycle_b_not,
            "MH": self.sl_cycle_mh,
            "MH'": self.sl_cycle_mh_not,
            "MV": self.sl_cycle_mv,
            "MV'": self.sl_cycle_mv_not,
            "MM": self.sl_cycle_mm,
            "MM'": self.sl_cycle_mm_not
        }

    def sl_moves(self, moves, times=1):
        """
        Apply a sequence of moves to the sub-label configuration.

        Args:
            moves (list): List of move notations (e.g., ["R", "U'"]).
            times (int): Number of times to apply the sequence.

        Returns:
            Updated sub-label configuration after applying moves.
        """
        for _ in range(times):
            if self.sl_config:
                self.sl_config = cycle.cycle_product(
                    self.sl_config, *[self.sl_mapping[move] for move in moves]
                )
            else:
                self.sl_config = cycle.cycle_product(
                    *[self.sl_mapping[move] for move in moves]
                )
        return self.sl_config
    
    def sl_move_to_cycle(self, M):
        """
        Convert a sequence of moves to their combined cycle representation.

        Args:
            M (list): List of move notations.

        Returns:
            Combined cycle representation.
        """
        return cycle.cycle_product(*[self.sl_mapping[move] for move in M])

    # --- Cycle representations for generator moves ---

    @property
    def sl_cycle_r(self):
        """Cycle for R (right face clockwise) move."""
        return [
            ('c1b', 'c2a', 'c3b', 'c4a'),
            ('e1a', 'e8a', 'e9a', 'e2a'),
            ('c2b', 'c3a', 'c4b', 'c1a'),
            ('c4c', 'c1c', 'c2c', 'c3c'),
            ('e2b', 'e1b', 'e8b', 'e9b')
        ]

    @property
    def sl_cycle_r_not(self):
        """Cycle for R' (right face counter-clockwise) move."""
        return [
            ('c1b', 'c4a', 'c3b', 'c2a'),
            ('e1a', 'e2a', 'e9a', 'e8a'),
            ('c2b', 'c1a', 'c4b', 'c3a'),
            ('c4c', 'c3c', 'c2c', 'c1c'), 
            ('e2b', 'e9b', 'e8b', 'e1b')
        ]

    @property
    def sl_cycle_l(self):
        """Cycle for L (left face clockwise) move."""
        return [
            ('c6b', 'c5a', 'c7b', 'c8a'),
            ('e11a', 'e4a', 'e5a', 'e6a'), 
            ('c8b', 'c6a', 'c5b', 'c7a'),
            ('c5c', 'c7c', 'c8c', 'c6c'), 
            ('e4b', 'e5b', 'e6b', 'e11b')
        ]

    @property
    def sl_cycle_l_not(self):
        """Cycle for L' (left face counter-clockwise) move."""
        return [
            ('c6b', 'c8a', 'c7b', 'c5a'), 
            ('e11a', 'e6a', 'e5a', 'e4a'), 
            ('c8b', 'c7a', 'c5b', 'c6a'), 
            ('c5c', 'c6c', 'c8c', 'c7c'), 
            ('e4b', 'e11b', 'e6b', 'e5b')
        ]
    
    @property 
    def sl_cycle_u(self):
        """Cycle for U (up face clockwise) move."""
        return [
            ('c6b', 'c1c', 'c4b', 'c5c'), 
            ('e10b', 'e2b', 'e3b', 'e4b'), 
            ('c1b', 'c4c', 'c5b', 'c6c'), 
            ('c5a', 'c6a', 'c1a', 'c4a'), 
            ('e3a', 'e4a', 'e10a', 'e2a')
        ]

    @property
    def sl_cycle_u_not(self):
        """Cycle for U' (up face counter-clockwise) move."""
        return [
            ('c6b', 'c5c', 'c4b', 'c1c'), 
            ('e10b', 'e4b', 'e3b', 'e2b'), 
            ('c1b', 'c6c', 'c5b', 'c4c'), 
            ('c5a', 'c4a', 'c1a', 'c6a'), 
            ('e3a', 'e2a', 'e10a', 'e4a')
        ]

    @property
    def sl_cycle_d(self):
        """Cycle for D (down face clockwise) move."""
        return [
            ('c8b', 'c7c', 'c3b', 'c2c'), 
            ('e7b', 'e6b', 'e12b', 'e8b'), 
            ('c2b', 'c8c', 'c7b', 'c3c'), 
            ('c7a', 'c3a', 'c2a', 'c8a'), 
            ('e12a', 'e8a', 'e7a', 'e6a')
        ]

    @property
    def sl_cycle_d_not(self):
        """Cycle for D' (down face counter-clockwise) move."""
        return [
            ('c8b', 'c2c', 'c3b', 'c7c'), 
            ('e7b', 'e8b', 'e12b', 'e6b'), 
            ('c2b', 'c3c', 'c7b', 'c8c'), 
            ('c7a', 'c8a', 'c2a', 'c3a'), 
            ('e12a', 'e6a', 'e7a', 'e8a')
        ]
    
    @property
    def sl_cycle_f(self):
        """Cycle for F (front face clockwise) move."""
        return [
            ('c6b', 'c8b', 'c2b', 'c1b'), 
            ('e10b', 'e11a', 'e7b', 'e1a'), 
            ('c1c', 'c6a', 'c8c', 'c2a'), 
            ('e1b', 'e10a', 'e11b', 'e7a'), 
            ('c2c', 'c1a', 'c6c', 'c8a')
        ]

    @property
    def sl_cycle_f_not(self):
        """Cycle for F' (front face counter-clockwise) move."""
        return [
            ('c6b', 'c1b', 'c2b', 'c8b'), 
            ('e10b', 'e1a', 'e7b', 'e11a'), 
            ('c1c', 'c2a', 'c8c', 'c6a'), 
            ('e1b', 'e7a', 'e11b', 'e10a'), 
            ('c2c', 'c8a', 'c6c', 'c1a')
        ]

    @property
    def sl_cycle_b(self):
        """Cycle for B (back face clockwise) move."""
        return [
            ('c4c', 'c3a', 'c7c', 'c5a'), 
            ('e9b', 'e12a', 'e5b', 'e3a'), 
            ('c3c', 'c7a', 'c5c', 'c4a'), 
            ('c5b', 'c4b', 'c3b', 'c7b'), 
            ('e3b', 'e9a', 'e12b', 'e5a')
        ]

    @property
    def sl_cycle_b_not(self):
        """Cycle for B' (back face counter-clockwise) move."""
        return [
            ('c4c', 'c5a', 'c7c', 'c3a'), 
            ('e9b', 'e3a', 'e5b', 'e12a'), 
            ('c3c', 'c4a', 'c5c', 'c7a'), 
            ('c5b', 'c7b', 'c3b', 'c4b'), 
            ('e3b', 'e5a', 'e12b', 'e9a')
        ]

    @property
    def sl_cycle_mv(self):
        """Cycle for MV (vertical middle slice) move."""
        return [
            ("e3a", "e10b", "e7a", "e12b"),
            ("e3b", "e10a", "e7b", "e12a"),
            ("cf", "cd", "cb", "ct")
        ]

    @property
    def sl_cycle_mv_not(self):
        """Cycle for MV' (vertical middle slice counter-clockwise) move."""
        return [
            ("e12b", "e7a", "e10b", "e3a"),
            ("e12a", "e7b", "e10a", "e3b"),
            ("ct", "cb", "cd", "cf")
        ]
    
    @property
    def sl_cycle_mh(self):
        """Cycle for MH (horizontal middle slice) move."""
        return [
            ("e5a", "e11b", "e1a", "e9b"),
            ("e5b", "e11a", "e1b", "e9a"),
            ("cf", "cr", "cb", "cl")
        ]

    @property
    def sl_cycle_mh_not(self):
        """Cycle for MH' (horizontal middle slice counter-clockwise) move."""
        return [
            ("e9b", "e1a", "e11b", "e5a"),
            ("e9a", "e1b", "e11a", "e5b"),
            ("cl", "cb", "cr", "cf")
        ]
    
    @property
    def sl_cycle_mm(self):
        """Cycle for MM (middle slice perpendicular to down face) move."""
        return [
            ("e2a", "e4b", "e6a", "e8b"),
            ("e2b", "e4a", "e6b", "e8a"),
            ("ct", "cl", "cd", "cr")
        ]
    
    @property
    def sl_cycle_mm_not(self):
        """Cycle for MM' (middle slice perpendicular to down face counter-clockwise) move."""
        return [
            ("e8b", "e6a", "e4b", "e2a"),
            ("e8a", "e6b", "e4a", "e2b"),
            ("cr", "cd", "cl", "ct")
        ]