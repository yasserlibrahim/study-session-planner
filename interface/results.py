"""Results section: side-by-side solver results and the DP table."""
import pandas as pd
import streamlit as st

# Show the DP table only when it is small enough to read on the page.
MAX_TABLE_ROWS = 12
MAX_TABLE_COLUMNS = 121


def show_result(title, result, tasks):
    """Display one solver's totals and its selected tasks."""
    st.markdown(f"**{title}**")
    score, used, unused = st.columns(3)
    score.metric("Total score", result.total_score)
    used.metric("Total time", f"{result.total_duration} min")
    unused.metric("Unused time", f"{result.unused_time} min")

    by_id = {task.id: task for task in tasks}
    chosen = [by_id[task_id] for task_id in result.selected_task_ids]
    if chosen:
        table = pd.DataFrame([vars(task) for task in chosen])
        st.dataframe(table, hide_index=True, width="stretch")
    else:
        st.write("No tasks selected.")


def show_comparison(greedy, dp, tasks):
    """Place the greedy and DP results next to each other and compare scores."""
    st.subheader("3. Results")
    left, right = st.columns(2)
    with left:
        show_result("Greedy (score per minute)", greedy, tasks)
    with right:
        if dp is None:
            st.info("The dynamic programming solver is not connected yet.")
        else:
            show_result("Dynamic programming (optimal)", dp, tasks)

    if dp is not None:
        gap = dp.total_score - greedy.total_score
        if gap > 0:
            st.warning(f"Greedy missed the best combination by {gap} points.")
        else:
            st.success("Greedy found an optimal plan for this input.")


def show_dp_table(table, tasks):
    """Display the DP table for small inputs and hide it for large ones."""
    if table is None:
        return
    st.subheader("4. Dynamic programming table")
    if len(table) > MAX_TABLE_ROWS or len(table[0]) > MAX_TABLE_COLUMNS:
        st.caption("The table is hidden for large inputs to keep the page usable.")
        return
    labels = ["(none)"] + [task.id for task in tasks]
    frame = pd.DataFrame(table, index=labels[:len(table)])
    frame.columns = [str(minutes) for minutes in range(len(table[0]))]
    st.caption("Row i, column t: best score using the first i tasks within t minutes.")
    st.dataframe(frame, width="stretch")
