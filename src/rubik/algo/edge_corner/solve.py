from . import (
    _Corner,
    _Edge
)

class CornerEdge(_Corner, _Edge):
    """
    Combines corner and edge solving logic for the Rubik's Cube.
    Inherits methods from both _Corner and _Edge classes.
    """

    def __init__(self, rubik):
        """
        Initialize the CornerEdge solver with a Rubik cube instance.

        Args:
            rubik (Rubik): An instance of the Rubik's Cube.
        """
        super().__init__(rubik)

    def solve(self):
        """
        Solve the cube by first solving all edges, then all corners.
        """
        self.solve_edges()
        self.solve_corners()