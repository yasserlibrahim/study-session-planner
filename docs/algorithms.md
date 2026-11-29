# Algorithm Documentation

## Dynamic Programming

**File:** `algorithms/dynamic_programming.py`

- `solve_dp(tasks, budget)`: Returns the optimal selection of study tasks using 0/1 Knapsack.
- `build_dp_table(tasks, budget)`: Returns the dynamic programming table for visualization.

Time complexity: O(nT)

Space complexity: O(nT)

## Exhaustive Search

**File:** `algorithms/exhaustive.py`

- `solve_exhaustive(tasks, budget)`: Evaluates every possible subset to find the optimal solution.

Time complexity: O(n × 2ⁿ)

Space complexity: O(n)

This algorithm is intended for small-input correctness verification.

## Input and Output

Both solvers accept a list of `Task` objects and an integer time budget. Inputs must be validated before calling the solvers.

Both return a `SolverResult` containing:

- `selected_task_ids`
- `total_duration`
- `total_score`
- `unused_time`

## Testing

Run the algorithm tests using:

`python -m pytest tests/test_algorithms.py -v`

Current results: 16 passing tests, including 50 randomized comparisons between dynamic programming and exhaustive search, boundary tests, feasibility checks, and DP table verification.