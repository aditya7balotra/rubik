from . import Permutation
import math

class Cycle(Permutation):
    """
    Cycle class for handling cycle notation and operations on permutations.
    Inherits from Permutation and provides methods for inverse, power, order,
    cycle product, commutator, and conjugate.
    """

    def __init__(self):
        """
        Initialize the Cycle object.
        """
        super().__init__()

    def inverse(self, cycle):
        """
        Compute the inverse of a cycle

        Args:
            cycle (list): Cycle represented as list or list of lists.

        Returns:
            list: cycle with elements reversed (inverse cycles).
        """
        return [i[::-1] for i in cycle]

    def power(self, cycle, pow):
        """
        Raise a cycle to a given power.

        Args:
            cycle (list): cycle.
            pow (int): Power to raise the cycle to.

        Returns:
            list: The resulting cycle after repeated application.
        """
        return self.cycle_product(*[cycle for i in range(pow)])


    def order(self, cycle):
        """
        Compute the order of a cycle (the number of times it must be applied to return to the identity).

        Args:
            cycle (list): cycle.

        Returns:
            int: The order of the cycle.
        """
        if len(cycle) == 0:
            return 0
        if len(cycle) > 1:
            # For multiple cycles, order is the least common multiple of their lengths
            order = math.lcm(*[len(i) for i in cycle])
            return order
        # For a single cycle, order is its length
        return len(cycle[0])

    def cycle_product(self, *cycles):
        """
        Compute the product of cycles (composition of permutations).
        Each cycle can be a tuple like (1,2,3) or a list of such tuples.

        Args:
            *cycles: Variable number of cycles for the product.

        Returns:
            list: Resulting permutation in disjoint cycle notation.
        """
        # Flatten cycles in case some are lists of cycles
        flat_cycles = []
        for c in cycles:
            if isinstance(c[0], (list, tuple)):  # list of cycles
                flat_cycles.extend(c)
            else:
                flat_cycles.append(c)

        # Step 1: Build permutation mapping for each cycle
        def cycle_to_map(cycle):
            mapping = {}
            k = len(cycle)
            for i in range(k):
                mapping[cycle[i]] = cycle[(i+1) % k]
            return mapping

        # Step 2: Compose all cycles (right to left)
        def compose(f, g):
            """
            Return composition f∘g (apply g first, then f).

            Args:
                f (dict): First mapping.
                g (dict): Second mapping.

            Returns:
                dict: Composed mapping.
            """
            keys = set(f) | set(g)
            h = {}
            for x in keys:
                h[x] = f.get(g.get(x, x), g.get(x, x))
            return h

        perm = {}
        for cyc in reversed(flat_cycles):  # right-to-left composition
            perm = compose(cycle_to_map(cyc), perm)

        # Step 3: Extract disjoint cycles from the mapping
        visited = set()
        result = []
        for start in perm:
            if start not in visited:
                cycle = []
                x = start
                while x not in visited:
                    visited.add(x)
                    cycle.append(x)
                    x = perm.get(x, x)
                if len(cycle) > 1:
                    result.append(tuple(cycle))

        return result

    def commutator(self, M, N):
        """
        Compute the commutator of two cycles: MNM'N'

        Args:
            M (list): First cycle.
            N (list): Second cycle.

        Returns:
            list: The commutator cycle product.
        """
        return self.cycle_product(
            M,
            N,
            self.inverse(M),
            self.inverse(N)
        )

    def conjugate(self, M, N):
        """
        Compute the conjugate of two cycles: MNM'

        Args:
            M (list): First cycle.
            N (list): Second cycle.

        Returns:
            list: The conjugate cycle product.
        """
        return self.cycle_product(
            M,
            N,
            self.inverse(M)
        )
