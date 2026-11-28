"""Input tests for task validation and the time budget."""
import pytest

from models import Task
from validation import ValidationError, validate_budget, validate_tasks


def row(id="T1", name="Recursion", duration="10", score="60"):
    """Build one task row the way the interface or CSV reader provides it."""
    return {"id": id, "name": name, "duration": duration, "score": score}


def test_valid_row_becomes_task():
    assert validate_tasks([row()]) == [Task("T1", "Recursion", 10, 60)]


def test_spaces_are_trimmed():
    tasks = validate_tasks([row(id=" T1 ", name=" Recursion ", duration=" 10 ")])
    assert tasks == [Task("T1", "Recursion", 10, 60)]


def test_empty_list_gives_no_tasks():
    assert validate_tasks([]) == []


def test_fully_blank_rows_are_skipped():
    blank = {"id": "", "name": " ", "duration": None, "score": ""}
    assert len(validate_tasks([row(), blank])) == 1


def test_zero_score_is_allowed():
    assert validate_tasks([row(score="0")])[0].score == 0


@pytest.mark.parametrize("field", ["id", "name", "duration", "score"])
def test_missing_field_is_rejected(field):
    bad = row()
    bad[field] = ""
    with pytest.raises(ValidationError, match=f"missing value for '{field}'"):
        validate_tasks([bad])


@pytest.mark.parametrize("value", ["abc", "10.5", "1e2"])
def test_invalid_number_is_rejected(value):
    with pytest.raises(ValidationError, match="whole number"):
        validate_tasks([row(duration=value)])


@pytest.mark.parametrize("value", ["0", "-5"])
def test_nonpositive_duration_is_rejected(value):
    with pytest.raises(ValidationError, match="greater than 0"):
        validate_tasks([row(duration=value)])


def test_negative_score_is_rejected():
    with pytest.raises(ValidationError, match="cannot be negative"):
        validate_tasks([row(score="-1")])


def test_duplicate_id_is_rejected():
    with pytest.raises(ValidationError, match="duplicate task ID 'T1'"):
        validate_tasks([row(), row(name="Sorting")])


def test_error_reports_row_number():
    with pytest.raises(ValidationError, match="Row 3"):
        validate_tasks([row(), row(id="T2", duration="x")], first_row=2)


@pytest.mark.parametrize("value, expected", [(60, 60), ("45", 45), (0, 0), (30.0, 30)])
def test_valid_budget(value, expected):
    assert validate_budget(value) == expected


@pytest.mark.parametrize("value", [-1, "-10"])
def test_negative_budget_is_rejected(value):
    with pytest.raises(ValidationError, match="cannot be negative"):
        validate_budget(value)


@pytest.mark.parametrize("value", ["abc", 2.5, "", True])
def test_invalid_budget_is_rejected(value):
    with pytest.raises(ValidationError, match="whole number"):
        validate_budget(value)
