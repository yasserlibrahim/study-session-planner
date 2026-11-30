import csv
import random
import statistics
import time
from pathlib import Path

from models import Task
from algorithms.dynamic_programming import solve_dp
from algorithms.greedy import greedy_select as solve_greedy


SEED = 42
REPETITIONS = 5
INPUTS_PER_CONFIG = 5
RESULTS_DIR = Path("results")


# Generate reproducible study tasks.
def generate_tasks(n, seed):
    rng = random.Random(seed)

    return [
        Task(
            id=f"T{i + 1}",
            name=f"Task {i + 1}",
            duration=rng.randint(5, 60),
            score=rng.randint(1, 100)
        )
        for i in range(n)
    ]


# Measure median solver execution time in milliseconds.
def measure_runtime(solver, tasks, budget):
    runtimes = []

    for _ in range(REPETITIONS):
        start = time.perf_counter()
        solver(tasks, budget)
        end = time.perf_counter()

        runtimes.append((end - start) * 1000)

    return statistics.median(runtimes)


# Compare both algorithms under the same conditions.
def benchmark_configuration(n, budget):
    dp_times = []
    greedy_times = []
    score_gaps = []

    for i in range(INPUTS_PER_CONFIG):
        tasks = generate_tasks(n, SEED + i)

        dp_times.append(
            measure_runtime(solve_dp, tasks, budget)
        )

        greedy_times.append(
            measure_runtime(solve_greedy, tasks, budget)
        )

        dp_result = solve_dp(tasks, budget)
        greedy_result = solve_greedy(tasks, budget)

        score_gaps.append(
            dp_result.total_score - greedy_result.total_score
        )

    return {
        "task_count": n,
        "budget": budget,
        "dp_runtime_ms": statistics.median(dp_times),
        "greedy_runtime_ms": statistics.median(greedy_times),
        "average_score_gap": statistics.mean(score_gaps),
        "max_score_gap": max(score_gaps),
        "greedy_optimal_rate": score_gaps.count(0) / len(score_gaps)
    }


# Save experimental results to a CSV file.
def save_results(filename, rows):
    RESULTS_DIR.mkdir(exist_ok=True)

    with open(
        RESULTS_DIR / filename,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:
        writer = csv.DictWriter(
            file, fieldnames=rows[0].keys()
        )
        writer.writeheader()
        writer.writerows(rows)


def main():
    task_results = []
    budget_results = []

    # Experiment 1: Increase the number of tasks.
    for n in range(20, 201, 20):
        result = benchmark_configuration(n, 300)
        task_results.append(result)
        print(f"Task benchmark: {n} tasks completed")

    # Experiment 2: Increase the time budget.
    for budget in range(60, 601, 60):
        result = benchmark_configuration(100, budget)
        budget_results.append(result)
        print(f"Budget benchmark: {budget} minutes completed")

    save_results("task_scalability.csv", task_results)
    save_results("budget_scalability.csv", budget_results)

    print("\nBenchmark results saved successfully.")


if __name__ == "__main__":
    main()