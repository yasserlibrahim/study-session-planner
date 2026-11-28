"""Task entry section: edit tasks in a table or upload a CSV file."""
import pandas as pd
import streamlit as st

from csv_loader import load_tasks_from_csv
from validation import REQUIRED_FIELDS, validate_budget, validate_tasks

SAMPLE_CSV = "data/sample_tasks.csv"


def sample_table():
    """Starting table for manual entry, filled with the sample tasks."""
    tasks = load_tasks_from_csv(SAMPLE_CSV)
    rows = [{"id": t.id, "name": t.name, "duration": str(t.duration), "score": str(t.score)}
            for t in tasks]
    return pd.DataFrame(rows, columns=REQUIRED_FIELDS)


def tasks_from_table():
    """Show an editable task table and return the validated tasks."""
    columns = {
        "id": st.column_config.TextColumn("ID"),
        "name": st.column_config.TextColumn("Task name"),
        "duration": st.column_config.TextColumn("Duration (min)"),
        "score": st.column_config.TextColumn("Priority score"),
    }
    edited = st.data_editor(sample_table(), num_rows="dynamic", column_config=columns,
                            hide_index=True, width="stretch", key="task_table")
    # Turn empty cells into None so validation reports them as missing.
    rows = edited.astype(object).where(edited.notna(), None).to_dict("records")
    return validate_tasks(rows)


def tasks_from_upload():
    """Show a CSV uploader and return the validated tasks (None until a file is chosen)."""
    uploaded = st.file_uploader("CSV file with columns: id, name, duration, score", type="csv")
    return load_tasks_from_csv(uploaded) if uploaded else None


def task_input_section():
    """Collect tasks and the time budget. Raises ValidationError on bad input.

    tasks is None while the user has not chosen a CSV file yet.
    """
    st.subheader("1. Review tasks")
    method = st.radio("Enter tasks by", ["Editing the table", "Uploading a CSV"], horizontal=True)
    tasks = tasks_from_table() if method == "Editing the table" else tasks_from_upload()

    st.subheader("2. Time budget")
    budget = st.number_input("Available minutes", min_value=0, value=60, step=5)
    return tasks, validate_budget(budget)
