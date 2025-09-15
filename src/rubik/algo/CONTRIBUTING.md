# Contributing to algo

Ready to add your own algorithm? Here’s what you need to know before you start.

## Structure & Organization

- **One Algorithm, One Sub-package:**  
  Each new algorithm should live in its own sub-package (folder) inside `algo/`.  
  Example:  
  ```
  algo/
    your_algorithm/
      __init__.py
      solve.py
  ```

## Using the Algo Class

- **Hierarchy & Access:**  
  Get familiar with the `Algo` class in [`algo/__init__.py`](../algo/__init__.py).  
  It helps organize and access different solving tools and algorithms.

## The solve.py Convention

- **Common Interface:**  
  Each sub-package should have a `solve.py` file containing a class with a `solve` method.  
  This method solves it using your algorithm, making things easy and consistent for users.
  Example:
  ```python
  class YourAlgorithmSolver(...):
      def solve(...):
          # Your solving logic here
  ```
  See [`algo/edge_corner/solve.py`](../algo/edge_corner/solve.py)

## Know Your Tools

- **Rubik & Cycle Classes:**  
  Make sure you understand the key methods and attributes of [`Rubik()`](../cube/cube.py) and [`Cycle()`](../group_theory/permutation/cycle.py).  
  These are essential for manipulating and solving the cube.

## Style & Readability

- **Follow the Main [CONTRIBUTING.md](/CONTRIBUTING.md):**  
  Stick to the main repo’s style and documentation guidelines.
- **Keep It Clean:**  
  - Use clear names
  - Add helpful comments
  - Document your class and methods

## Suggestions

- Add a README in your sub-package to explain your algorithm.
- Test your solver with different cube states.
- If you’re unsure about structure or naming, open an issue or ask for feedback.

---

Thanks for contributing! If you have questions, feel free to reach out or start a discussion. Happy coding!