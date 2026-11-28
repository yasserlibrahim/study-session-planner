"""Input tests for loading tasks from CSV files."""
import io

import pytest

from csv_loader import load_tasks_from_csv
from validation import ValidationError


def write_csv(tmp_path, text):
    """Save CSV text to a temporary file and return its path."""
    path = tmp_path / "tasks.csv"
    path.write_text(text, encoding="utf-8")
    return path


def test_sample_file_loads():
    tasks = load_tasks_from_csv("data/sample_tasks.csv")
    assert [task.id for task in tasks] == ["T1", "T2", "T3"]


def test_uploaded_bytes_load():
    upload = io.BytesIO(b"id,name,duration,score\nT1,Recursion,10,60\n")
    assert load_tasks_from_csv(upload)[0].duration == 10


def test_header_with_bom_and_capitals_loads(tmp_path):
    path = write_csv(tmp_path, "﻿ID,Name,Duration,Score\nT1,Recursion,10,60\n")
    assert load_tasks_from_csv(path)[0].id == "T1"


def test_empty_file_gives_no_tasks(tmp_path):
    assert load_tasks_from_csv(write_csv(tmp_path, "")) == []


def test_header_only_gives_no_tasks(tmp_path):
    assert load_tasks_from_csv(write_csv(tmp_path, "id,name,duration,score\n")) == []


def test_missing_column_is_rejected(tmp_path):
    path = write_csv(tmp_path, "id,name,duration\nT1,Recursion,10\n")
    with pytest.raises(ValidationError, match="missing column"):
        load_tasks_from_csv(path)


def test_short_row_is_rejected(tmp_path):
    path = write_csv(tmp_path, "id,name,duration,score\nT1,Recursion,10\n")
    with pytest.raises(ValidationError, match="Row 2: missing value for 'score'"):
        load_tasks_from_csv(path)


def test_extra_values_are_rejected(tmp_path):
    path = write_csv(tmp_path, "id,name,duration,score\nT1,Recursion,10,60,99\n")
    with pytest.raises(ValidationError, match="too many values"):
        load_tasks_from_csv(path)


def test_negative_value_in_csv_is_rejected(tmp_path):
    path = write_csv(tmp_path, "id,name,duration,score\nT1,Recursion,-10,60\n")
    with pytest.raises(ValidationError, match="Row 2: duration must be greater than 0"):
        load_tasks_from_csv(path)
