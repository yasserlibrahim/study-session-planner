"""Connects the interface to the solver functions.

The dynamic programming solver is looked up by name so the interface keeps
working while that module is still being written.
Expected functions in algorithms/dynamic_programming.py:
    solve_dp(tasks, capacity) -> SolverResult
    build_dp_table(tasks, capacity) -> list of rows (n + 1 rows, capacity + 1 columns)
"""
from algorithms import dynamic_programming
from algorithms.greedy import greedy_select


def run_greedy(tasks, budget):
    """Run the greedy baseline."""
    return greedy_select(tasks, budget)


def run_dp(tasks, budget):
    """Run the dynamic programming solver, or return None if it is not available."""
    solver = getattr(dynamic_programming, "solve_dp", None)
    return solver(tasks, budget) if solver else None


def get_dp_table(tasks, budget):
    """Return the DP table, or None if the table builder is not available."""
    builder = getattr(dynamic_programming, "build_dp_table", None)
    return builder(tasks, budget) if builder else None
