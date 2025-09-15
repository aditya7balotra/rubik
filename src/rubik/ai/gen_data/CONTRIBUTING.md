# Contributing to gen_data

Ready to add your own data generation logic to `gen_data`? Here’s what you need to know before you start.

## Getting Started

- **Import the Rubik Class:**  
  All data generation should use the `Rubik` class from `cube/cube.py` as necessary.

- **Know Your Tools:**  
  The `Rubik` class provides useful methods and attributes:
  - `moves`: Apply moves easily.
  - `cubies`: Current cube state
  - `config_to_array()`: Converts config to array
  - `moves`: List of valid moves
  - `scramble(n)`: Scrambles the cube with `n` random moves  
    *(Tip: Use Python’s `random` module to randomize `n` for more diverse data)*

## Data Generation Function

- **Use a Function:**  
  Please wrap your data generation logic in a function, preferably named `gen_data`.  
  ```python
  def gen_data(rows, output_path, ...):
      # Your logic here
  ```
  - Accept parameters for number of rows, output file path, and any other necessary options.

- **Output Format:**  
  You can output data in any valid format (e.g., `.txt`, `.csv`, `.xlsx`).  
  Make sure your code clearly documents the format and structure.

## Originality

- **Don’t Duplicate Existing Methods:**  
  If your data generation or cube-solving method already exists in the repo, please propose a new approach or variation.

## Style & Readability

- **Follow the Main CONTRIBUTING.md:**  
  Please read and follow the main [`CONTRIBUTING.md`](/CONTRIBUTING.md) for code style and documentation standards.
- **Keep It Clean:**  
  - Use clear variable names
  - Add comments where needed
  - Document your function’s parameters and output

## Suggestions

- Add randomness to your scrambles for richer datasets.
- Share a brief description of your method in your PR.
- If you’re unsure, open an issue to discuss your idea before coding.
- Better if you also include the dataset generated into datasets/ following the structure.
---

Thanks for contributing! If you have questions, feel free to ask or open an issue. Happy coding!