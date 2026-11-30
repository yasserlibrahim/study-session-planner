import csv
from pathlib import Path

import matplotlib.pyplot as plt


RESULTS_DIR = Path("results")


# Load benchmark results from a CSV file.
def load_results(filename):
    with open(RESULTS_DIR / filename, encoding="utf-8") as file:
        return list(csv.DictReader(file))


# Compare the execution times of both algorithms.
def plot_runtime(rows, x_key, x_label, filename):
    x = [int(row[x_key]) for row in rows]
    dp = [float(row["dp_runtime_ms"]) for row in rows]
    greedy = [float(row["greedy_runtime_ms"]) for row in rows]

    plt.figure(figsize=(9, 5))

    plt.plot(x, dp, marker="o", label="Dynamic Programming")
    plt.plot(x, greedy, marker="s", label="Greedy")

    plt.xlabel(x_label)
    plt.ylabel("Median runtime (ms)")
    plt.title(f"Algorithm Runtime vs. {x_label}")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.tight_layout()

    plt.savefig(RESULTS_DIR / filename, dpi=300)
    plt.close()


# Show how much priority score the greedy algorithm misses.
def plot_score_gap(rows, x_key, x_label, filename):
    x = [int(row[x_key]) for row in rows]
    gaps = [float(row["average_score_gap"]) for row in rows]

    plt.figure(figsize=(9, 5))

    plt.plot(x, gaps, marker="o")

    plt.xlabel(x_label)
    plt.ylabel("Average score gap (DP - Greedy)")
    plt.title(f"Solution Quality vs. {x_label}")
    plt.grid(alpha=0.3)
    plt.tight_layout()

    plt.savefig(RESULTS_DIR / filename, dpi=300)
    plt.close()


def main():
    task_results = load_results("task_scalability.csv")
    budget_results = load_results("budget_scalability.csv")

    plot_runtime(
        task_results,
        "task_count",
        "Number of Tasks",
        "runtime_vs_tasks.png"
    )

    plot_runtime(
        budget_results,
        "budget",
        "Time Budget (minutes)",
        "runtime_vs_budget.png"
    )

    plot_score_gap(
        task_results,
        "task_count",
        "Number of Tasks",
        "score_gap_vs_tasks.png"
    )

    plot_score_gap(
        budget_results,
        "budget",
        "Time Budget (minutes)",
        "score_gap_vs_budget.png"
    )

    print("All performance graphs saved successfully.")


if __name__ == "__main__":
    main()