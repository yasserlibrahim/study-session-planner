"""Tests for the greedy baseline solver."""
import random

import pytest

from algorithms.greedy import greedy_select
from models import Task

DEMO_TASKS = [
    Task("T1", "Recursion practice", 10, 60),
    Task("T2", "Sorting practice", 20, 100),
    Task("T3", "Dynamic programming practice", 30, 120),
]


def check_feasible(tasks, capacity, result):
    """Shared correctness checks for any solver result."""
    by_id = {task.id: task for task in tasks}
    chosen = result.selected_task_ids
    assert all(task_id in by_id for task_id in chosen)
    assert len(chosen) == len(set(chosen))
    assert result.total_duration == sum(by_id[i].duration for i in chosen)
    assert result.total_score == sum(by_id[i].score for i in chosen)
    assert result.total_duration <= capacity
    assert result.unused_time == capacity - result.total_duration


def test_greedy_succeeds_with_60_minutes():
    result = greedy_select(DEMO_TASKS, 60)
    assert sorted(result.selected_task_ids) == ["T1", "T2", "T3"]
    assert result.total_score == 280
    assert result.unused_time == 0


def test_greedy_misses_best_with_50_minutes():
    # Optimal is T2 + T3 = 220 points; greedy stops at 160.
    result = greedy_select(DEMO_TASKS, 50)
    assert result.selected_task_ids == ["T1", "T2"]
    assert result.total_score == 160
    assert result.unused_time == 20


def test_empty_task_list():
    result = greedy_select([], 60)
    assert result.selected_task_ids == []
    assert result.total_score == 0
    assert result.unused_time == 60


def test_zero_budget():
    result = greedy_select(DEMO_TASKS, 0)
    assert result.selected_task_ids == []
    assert result.unused_time == 0


def test_all_tasks_too_long():
    assert greedy_select(DEMO_TASKS, 5).selected_task_ids == []


def test_exact_fit():
    result = greedy_select([Task("A", "Graphs", 45, 90)], 45)
    assert result.selected_task_ids == ["A"]
    assert result.unused_time == 0


def test_zero_score_tasks_are_feasible():
    tasks = [Task("A", "Review", 10, 0), Task("B", "Notes", 5, 0)]
    result = greedy_select(tasks, 20)
    assert result.total_score == 0
    check_feasible(tasks, 20, result)


def test_ties_are_broken_the_same_way():
    tasks = [Task("B", "Two", 10, 50), Task("A", "One", 10, 50)]
    assert greedy_select(tasks, 10).selected_task_ids == ["A"]


def test_negative_capacity_is_rejected():
    with pytest.raises(ValueError):
        greedy_select(DEMO_TASKS, -1)


@pytest.mark.parametrize("seed", range(20))
def test_random_inputs_stay_feasible(seed):
    rng = random.Random(seed)
    tasks = [Task(f"T{i}", f"Task {i}", rng.randint(1, 60), rng.randint(0, 100))
             for i in range(rng.randint(0, 15))]
    capacity = rng.randint(0, 200)
    check_feasible(tasks, capacity, greedy_select(tasks, capacity))
