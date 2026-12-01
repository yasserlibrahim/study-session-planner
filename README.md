# Study Session Planner

CSCE 4110 – Algorithms | Team 35 | Fall 2026  
University of North Texas

## Team Members

- Yasser Leonce Ibrahim
- Orlane Raissa Aka

## Project Overview

The Study Session Planner helps students select the best
combination of study tasks within a limited time budget.
Each task has an estimated duration and a priority score.

The application compares Dynamic Programming and Greedy
algorithms to demonstrate the trade-off between solution
optimality and computational efficiency. Exhaustive search
is used to verify correctness on small inputs.

## Features

- Manual study task entry
- CSV file upload
- Input validation
- Optimal task selection using 0/1 Knapsack
- Greedy selection based on score per minute
- Side-by-side algorithm comparison
- Dynamic programming table visualization
- Automated correctness and boundary testing
- Performance benchmarking and visualization

## Algorithms

| Algorithm | Time Complexity | Space Complexity | Optimal |
|---|---|---|---|
| Dynamic Programming | O(nT) | O(nT) | Yes |
| Greedy | O(n log n) | O(n) | No |
| Exhaustive Search | O(n × 2^n) | O(n) | Yes |

Where `n` is the number of tasks and `T` is the time
budget in minutes.

Exhaustive search is intended for small-input correctness
verification rather than large-scale planning.

## Technologies

- Python
- Streamlit
- pytest
- Matplotlib
- Git and GitHub

## Installation

Clone the repository:

```bash
git clone https://github.com/yasserlibrahim/study-session-planner.git
cd study-session-planner
```

Create a Python virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment on Windows (PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

For macOS or Linux:

```bash
source .venv/bin/activate
```

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

## Running the Application

From the project root, run:

```bash
python -m streamlit run app.py
```

Open http://localhost:8501 in your browser if the
application does not open automatically.

## Example Usage

Enter the following study tasks:

| Task ID | Task Name | Duration (min) | Score |
|---|---|---:|---:|
| T1 | Recursion practice | 10 | 60 |
| T2 | Sorting practice | 20 | 100 |
| T3 | Dynamic programming practice | 30 | 120 |

Set the available study time to 50 minutes and click
"Plan my session".

Expected results:

| Metric | Dynamic Programming | Greedy |
|---|---:|---:|
| Selected tasks | T2, T3 | T1, T2 |
| Total duration | 50 min | 30 min |
| Unused time | 0 min | 20 min |
| Total score | 220 | 160 |

In this example, Dynamic Programming achieves a 37.5%
higher priority score than the Greedy algorithm.

A sample CSV file is available in `data/sample_tasks.csv`.

## Testing

Run the automated test suite:

```bash
python -m pytest -v
```

The project has 81 passing automated tests covering:

- Dynamic programming correctness
- Exhaustive search verification
- Greedy algorithm behavior
- Randomized input testing
- Boundary and feasibility cases
- Dynamic programming table verification
- CSV loading
- Input validation

## Performance Benchmarking

Run the performance experiments:

```bash
python -m benchmarks.benchmark
```

Generate the performance graphs:

```bash
python -m benchmarks.plot_results
```

The experiments evaluate:

- Task counts from 20 to 200
- Time budgets from 60 to 600 minutes
- Median algorithm execution times
- Average and maximum priority score gaps
- Greedy optimal solution rates

Each configuration uses five seeded inputs and five
timed repetitions per algorithm for each input.

## Performance Results

### Runtime vs. Number of Tasks

![Runtime vs. Tasks](results/runtime_vs_tasks.png)

### Runtime vs. Time Budget

![Runtime vs. Budget](results/runtime_vs_budget.png)

### Score Gap vs. Number of Tasks

![Score Gap vs. Tasks](results/score_gap_vs_tasks.png)

### Score Gap vs. Time Budget

![Score Gap vs. Budget](results/score_gap_vs_budget.png)

Greedy was faster across all tested configurations.
Dynamic Programming consistently achieved an optimal
priority score for valid inputs, with a higher runtime
and memory requirement.

The benchmark CSV files and graphs are available in the
`results/` directory.

## Project Structure

- `algorithms/` - Optimization algorithms
- `benchmarks/` - Performance experiments and graph generation
- `data/` - Sample study task inputs
- `docs/` - Algorithm documentation
- `results/` - Benchmark results and performance graphs
- `tests/` - Automated tests
- `app.py` - Streamlit application
- `models.py` - Shared data models
- `validation.py` - Input validation
- `requirements.txt` - Project dependencies

## Limitations

- Study tasks cannot be partially completed.
- Tasks are assumed to be independent.
- Priority scores are provided by the user.
- Dynamic Programming requires more memory as the number
  of tasks and time budget increase.
- Benchmark results depend on the generated inputs and
  execution environment.

## Academic Purpose

This project was developed as the final team project
for CSCE 4110 – Algorithms at the University of North
Texas during the Fall 2026 semester.