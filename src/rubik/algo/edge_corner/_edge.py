from . import Algo
import numpy as np

class _Edge(Algo):
    """
    Handles edge solving logic for the Rubik's Cube.
    Provides methods to solve all 12 edges, check edge positions,
    and fix twisted edges using conjugate and commutator moves.
    """

    def __init__(self, rubik):
        """
        Initialize with a Rubik cube instance and set up basic edge algorithms.
        """
        super().__init__(rubik)

        # keeps other cubies intact
        self.swap_two_edge_two_corner= "MM' MV' D MV D D MM L D' L' R' D R L D' L' U' L D L' R' D' R L D L' MM' D' D' MV' D' MV MM U' U'"
    

    def edgie_in_btw(self, c1, c2, solved=True):
        """
        Find the edge cubie label that is common between two faces.

        Args:
            c1 (str): Label of the first face center cubie.
            c2 (str): Label of the second face center cubie.
            solved (bool): If True, use the solved state; otherwise, use the current state.

        Returns:
            str or None: The edge cubie label if found, else None.
        """
        # Select the cube state: solved or current
        state = self.rubik.label_cubies if solved else self.rubik.config_to_array()
        # Find common cubie labels between the two positions
        commons = np.intersect1d(
            state[np.where(state == c1)[0][0]],
            state[np.where(state == c2)[0][0]]
        )
        # Return the first edge cubie found among the commons
        if not len(commons) == 0:
            for cubie in commons:
                if cubie.startswith('e'):
                    return cubie

    def pos_edgie(self, edgie):
        """
        Find the index of an edge cubie in the current configuration.

        Args:
            edgie (str): Edge cubie label.

        Returns:
            int: Index of the edge position (0-11).
        """
        front, right, back, left, bottom, top = self.rubik.config_to_array()[[0, 1, 2, 3, 4, 5], 1, 1]
        edge_pairs = [
            (top, front),
            (top, left),
            (top, back),
            (top, right),
            (front, right),
            (front, left),
            (back, left),
            (back, right),
            (bottom, front),
            (bottom, left),
            (bottom, back),
            (bottom, right)
        ]
        for i in range(12):
            c1, c2 = edge_pairs[i]
            if self.edgie_in_btw(c1, c2, solved=False) == edgie:
                return i

    def solve_ur_edgie(self):
        """
        Solve the edge between the top and right face by positioning it correctly.
        Uses conjugate moves based on the current position of the target edge.
        """
        # Get center cubies of the top and right face
        right_center, top_center = self.rubik.config_to_array()[[1, 5], 1, 1]
        correct_edgie = self.edgie_in_btw(top_center, right_center)
        pos_correct_edgie = self.pos_edgie(correct_edgie)
        if pos_correct_edgie == 3:
            return

        # Mapping from position index to conjugate move
        _conjugate_moves = {
            0: None,
            1: "L F",
            2: "MV'",
            4: "F'",
            5: "F",
            6: "MH' F",
            7: "MH F'",
            8: "F F",
            9: "D F F",
            10: "MV MV",
            11: "D' F F"
        }

        conj = _conjugate_moves[pos_correct_edgie]

        if conj:
            move = self.rubik.conjugate(
                conj,
                self.swap_two_edge_two_corner
            )
            self.rubik.moves(move)
        else:
            self.rubik.moves(
                self.swap_two_edge_two_corner
            )

    def solve_top_edges(self):
        """
        Solve all top layer edges by positioning them correctly.
        """
        for i in range(4):
            self.rubik.moves("U MH D'")
            self.solve_ur_edgie()

    def solve_edges(self):
        """
        Solve all edges of the cube by rotating and applying top edge solutions.
        Then fix any twisted edges.
        """
        for i in range(6):
            self.rubik.moves(
                self.rubik.rotate_left
            )
            self.solve_top_edges()
        self.edge_solve_twists()

    def edge_is_twisted(self, edgie):
        """
        Check if a given edge cubie is twisted (incorrect orientation).

        Args:
            edgie (str): Edge cubie label.

        Returns:
            bool: True if twisted, False otherwise.
        """
        # Mapping for edge orientation checks
        _mappings = [
            [2, 3, 4, 10, "a", "ct"],
            [6, 7, 8, 12, "a", "cd"],
            [4, 5, 6, 11, "b", "cl"],
            [1, 2, 9, 8, "b", "cr"]
        ]

        for i in _mappings:
            if int(edgie[1:]) in i[:4]:
                center_pos = np.where(
                    self.rubik.config_to_array() == i[-1]
                )[0][0]

                if edgie + i[4] in self.rubik.config_to_array(sublabel=True)[center_pos]:
                    return False
                break
        return True

    def edge_solve_twists(self):
        """
        Fix twisted edges using conjugate and commutator moves.
        Iterates through specific edge positions and applies moves until oriented.
        """
        _conjugate_twist = [
            [5, 1, 2, "MM'"],
            [5, 0, 1, "B L"],
            [5, 1, 0, None],
            [0, 1, 2, "MH L'"],
            [1, 1, 0, "MH' L"],
            [2, 1, 0, "L"],
            [0, 1, 0, "L'"],
            [0, 2, 1, "D' L' L'"],
            [1, 2, 1, "MM' MM'"],
            [2, 2, 1, "D L' L'"],
            [3, 2, 1, "L' L'"]
        ]
        
        for i in _conjugate_twist:
            edgie = self.rubik.config_to_array()[*i[:3]]
            if self.edge_is_twisted(edgie):
                if i[-1]:
                    self.rubik.moves(
                        self.rubik.conjugate(
                            i[-1],
                            self.rubik.commutator(
                                "MM' D MM D' MM' D D MM",
                                "U"
                            )
                        )
                    )
                else:
                    self.rubik.moves(
                        self.rubik.commutator(
                            "MM' D MM D' MM' D D MM",
                            "U"
                        )
                    )

