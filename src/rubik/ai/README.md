# Rubik AI Module

Welcome to the AI module for the Rubik's Cube project! This directory is dedicated to data generation, datasets, and models that help solve and analyze the cube using machine learning and algorithmic approaches.

## Structure

- **datasets/**  
  Pre-generated data for training and testing AI models.
  - Examples:
    - [`edge_corner`](datasets/edge_corner.txt) contains features and solutions for the edge-corner solving method.
    - [`inverse`](datasets/inverse.txt) contains features and their corresponding inverse solutions.

- **gen_data/**  
  Scripts for generating new datasets.
  - Examples:
    - [`edge_corner.py`](gen_data/edge_corner.py) generates data using [edge_corner](../algo/edge_corner) method.
    - [`inverse.py`](gen_data/inverse.py) generates features and their inverses.
  - You can run these scripts directly to create custom datasets for experiments.

- **models/**  
  Placeholder for AI models and training scripts.  
  - Give it a try and see how far it goes.


## Want to contribute?

We love contributions! Please see `CONTRIBUTING.md` of respective for guidelines and tips.

---

Happy cubing and coding! 🚀