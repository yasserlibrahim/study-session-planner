"""Study Session Planner: Streamlit entry point.

Run with:  streamlit run app.py
"""
import streamlit as st

from interface.inputs import task_input_section
from interface.results import show_comparison, show_dp_table
from interface.solvers import get_dp_table, run_dp, run_greedy
from validation import ValidationError

st.set_page_config(page_title="Study Session Planner", layout="wide")
st.title("Study Session Planner")
st.caption("Choose whole review tasks that fit your time budget and maximize total priority score.")

try:
    tasks, budget = task_input_section()
except ValidationError as error:
    st.error(f"Invalid input: {error}")
    st.stop()

if tasks is None:
    st.stop()

if not tasks or budget == 0:
    st.info("No tasks or no time available, so the plan is empty.")

if st.button("Plan my session", type="primary"):
    greedy_result = run_greedy(tasks, budget)
    dp_result = run_dp(tasks, budget)
    show_comparison(greedy_result, dp_result, tasks)
    show_dp_table(get_dp_table(tasks, budget), tasks)
