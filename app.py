import streamlit as st
import pandas as pd
import plotly.express as px

from src.greedy import load_tasks, load_resources, greedy_schedule
from src.cpsat_solver import solve_cpsat
from src.metrics import calculate_kpis
from src.database import init_db, save_run, get_recent_runs


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Task Scheduler Optimization System",
    page_icon="📅",
    layout="wide"
)


# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

.main {
    background-color: #0e1117;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

.dashboard-title {
    font-size: 36px;
    font-weight: 800;
    color: #ffffff !important;
    margin-bottom: 8px;
}

.dashboard-subtitle {
    color: #cbd5e1 !important;
    font-size: 16px;
    margin-bottom: 25px;
}

.section-title {
    font-size: 24px;
    font-weight: 700;
    color: #60a5fa !important;
    margin-top: 25px;
    margin-bottom: 15px;
}

.metric-card {
    background: #1e293b;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #334155;
}

h1, h2, h3 {
    color: #f8fafc !important;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# DATABASE INITIALIZATION
# --------------------------------------------------

init_db()


# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

try:
    tasks = load_tasks()
    resources = load_resources()

except Exception as error:
    st.error(f"Unable to load project data: {error}")
    st.stop()


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown(
    '<div class="dashboard-title">'
    '📅 Task Scheduler Optimization System'
    '</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="dashboard-subtitle">'
    'Intelligent scheduling using Greedy Heuristic and CP-SAT Optimization'
    '</div>',
    unsafe_allow_html=True
)


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

st.sidebar.title("⚙️ Scheduler Settings")

st.sidebar.markdown(
    "Configure your scheduling parameters."
)

horizon = st.sidebar.slider(
    "Scheduling Horizon (Hours)",
    min_value=24,
    max_value=168,
    value=72,
    step=24
)

objective = st.sidebar.selectbox(
    "Optimization Objective",
    ["lateness", "makespan", "hybrid"]
)

time_limit = st.sidebar.slider(
    "Solver Time Limit (Seconds)",
    min_value=1,
    max_value=30,
    value=10
)

st.sidebar.markdown("---")

st.sidebar.info(
    "The system assigns tasks to qualified resources while "
    "considering dependencies, deadlines and working-hour constraints."
)


# --------------------------------------------------
# PROJECT OVERVIEW
# --------------------------------------------------

st.markdown(
    '<div class="section-title">📊 Project Overview</div>',
    unsafe_allow_html=True
)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Tasks", len(tasks))

with col2:
    st.metric("Available Resources", len(resources))

with col3:
    st.metric(
        "Total Workload",
        f"{sum(t['dur'] for t in tasks)} Hours"
    )

with col4:
    st.metric(
        "Scheduling Horizon",
        f"{horizon} Hours"
    )


# --------------------------------------------------
# INPUT DATA
# --------------------------------------------------

st.markdown(
    '<div class="section-title">📋 Input Data</div>',
    unsafe_allow_html=True
)

task_col, resource_col = st.columns(2)

with task_col:

    st.subheader("Task Details")

    task_df = pd.DataFrame([
        {
            "Task ID": t["task_id"],
            "Duration": t["dur"],
            "Deadline": t["ddl"],
            "Priority": t["prio"],
            "Required Skill": t["skill"],
            "Dependencies": ", ".join(t["deps"]) or "None"
        }
        for t in tasks
    ])

    st.dataframe(
        task_df,
        use_container_width=True,
        hide_index=True
    )


with resource_col:

    st.subheader("Resource Details")

    resource_df = pd.DataFrame([
        {
            "Resource ID": r["res_id"],
            "Skills": ", ".join(sorted(r["skills"])),
            "Shift Start": r["start"],
            "Shift End": r["end"],
            "Daily Capacity": r["max_per_day"]
        }
        for r in resources
    ])

    st.dataframe(
        resource_df,
        use_container_width=True,
        hide_index=True
    )


# --------------------------------------------------
# RUN SCHEDULER
# --------------------------------------------------

st.markdown(
    '<div class="section-title">🚀 Run Optimization</div>',
    unsafe_allow_html=True
)

if st.button(
    "▶ Generate Optimized Schedule",
    type="primary",
    use_container_width=True
):

    with st.spinner("Running scheduling algorithms..."):

        try:

            greedy_plan = greedy_schedule(
                tasks,
                resources,
                horizon=horizon
            )

            solver_status, optimized_plan = solve_cpsat(
                tasks,
                resources,
                horizon=horizon,
                objective=objective,
                time_limit=time_limit
            )

            greedy_kpis = calculate_kpis(
                greedy_plan,
                tasks,
                resources
            )

            optimized_kpis = calculate_kpis(
                optimized_plan,
                tasks,
                resources
            )

            save_run(
                "Greedy",
                objective,
                "SUCCESS",
                greedy_plan,
                greedy_kpis
            )

            save_run(
                "CP-SAT",
                objective,
                solver_status,
                optimized_plan,
                optimized_kpis
            )

            st.session_state["greedy_plan"] = greedy_plan
            st.session_state["optimized_plan"] = optimized_plan
            st.session_state["greedy_kpis"] = greedy_kpis
            st.session_state["optimized_kpis"] = optimized_kpis
            st.session_state["solver_status"] = solver_status

            st.success("Scheduling completed successfully!")

        except Exception as error:
            st.error(f"Scheduling failed: {error}")


# --------------------------------------------------
# OPTIMIZATION RESULTS
# --------------------------------------------------

if "optimized_plan" in st.session_state:

    greedy_plan = st.session_state["greedy_plan"]
    optimized_plan = st.session_state["optimized_plan"]

    greedy_kpis = st.session_state["greedy_kpis"]
    optimized_kpis = st.session_state["optimized_kpis"]

    solver_status = st.session_state["solver_status"]

    st.markdown("---")

    st.markdown(
        '<div class="section-title">📈 Optimization Results</div>',
        unsafe_allow_html=True
    )

    st.success(f"CP-SAT Solver Status: {solver_status}")

    st.subheader("Greedy vs CP-SAT Performance")

    comparison_df = pd.DataFrame([
        {
            "Performance Metric": "Total Tasks",
            "Greedy": greedy_kpis["total_tasks"],
            "CP-SAT": optimized_kpis["total_tasks"]
        },
        {
            "Performance Metric": "On-Time Tasks",
            "Greedy": greedy_kpis["on_time_tasks"],
            "CP-SAT": optimized_kpis["on_time_tasks"]
        },
        {
            "Performance Metric": "Late Tasks",
            "Greedy": greedy_kpis["late_tasks"],
            "CP-SAT": optimized_kpis["late_tasks"]
        },
        {
            "Performance Metric": "On-Time Percentage",
            "Greedy": f"{greedy_kpis['on_time_pct']}%",
            "CP-SAT": f"{optimized_kpis['on_time_pct']}%"
        },
        {
            "Performance Metric": "Total Lateness",
            "Greedy": greedy_kpis["total_lateness_h"],
            "CP-SAT": optimized_kpis["total_lateness_h"]
        },
        {
            "Performance Metric": "Average Duration",
            "Greedy": greedy_kpis["average_duration_h"],
            "CP-SAT": optimized_kpis["average_duration_h"]
        }
    ])

    st.dataframe(
        comparison_df,
        use_container_width=True,
        hide_index=True
    )


    # --------------------------------------------------
    # KPI CARDS
    # --------------------------------------------------

    st.subheader("Optimized Schedule KPIs")

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric(
            "On-Time Tasks",
            optimized_kpis["on_time_tasks"]
        )

    with c2:
        st.metric(
            "Late Tasks",
            optimized_kpis["late_tasks"]
        )

    with c3:
        st.metric(
            "On-Time Rate",
            f"{optimized_kpis['on_time_pct']}%"
        )

    with c4:
        st.metric(
            "Total Lateness",
            f"{optimized_kpis['total_lateness_h']} Hours"
        )


    # --------------------------------------------------
    # INTERACTIVE GANTT CHART
    # --------------------------------------------------

    st.markdown(
        '<div class="section-title">'
        '📊 Interactive Scheduling Gantt Chart'
        '</div>',
        unsafe_allow_html=True
    )

    gantt_data = []

    base_date = pd.Timestamp("2026-01-01")

    for item in optimized_plan:

        task = next(
            t for t in tasks
            if t["task_id"] == item["task_id"]
        )

        gantt_data.append({
            "Task": item["task_id"],
            "Resource": item["res_id"],
            "Start": base_date + pd.Timedelta(
                hours=item["start"]
            ),
            "End": base_date + pd.Timedelta(
                hours=item["end"]
            ),
            "Duration": item["end"] - item["start"],
            "Deadline": task["ddl"]
        })

    gantt_df = pd.DataFrame(gantt_data)

    if not gantt_df.empty:

        fig = px.timeline(
            gantt_df,
            x_start="Start",
            x_end="End",
            y="Task",
            color="Resource",
            hover_data=[
                "Duration",
                "Deadline",
                "Resource"
            ],
            title="Optimized Task Allocation"
        )

        fig.update_yaxes(
            autorange="reversed",
            title="Tasks"
        )

        fig.update_xaxes(
            title="Project Timeline",
            tickformat="%d %b, %H:%M"
        )

        fig.update_layout(
            height=450,
            template="plotly_dark",
            legend_title="Assigned Resource",
            hovermode="closest",
            margin=dict(
                l=40,
                r=40,
                t=60,
                b=40
            )
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    else:
        st.warning(
            "No optimized tasks available for Gantt Chart."
        )


    # --------------------------------------------------
    # RESOURCE UTILIZATION
    # --------------------------------------------------

    st.markdown(
        '<div class="section-title">'
        '👥 Resource Utilization'
        '</div>',
        unsafe_allow_html=True
    )

    utilization_df = pd.DataFrame([
        {
            "Resource": rid,
            "Allocated Hours": hours
        }
        for rid, hours in optimized_kpis["utilization_h"].items()
    ])

    if not utilization_df.empty:

        fig2 = px.bar(
            utilization_df,
            x="Resource",
            y="Allocated Hours",
            color="Resource",
            title="Total Allocated Hours per Resource",
            text_auto=True
        )

        fig2.update_layout(
            template="plotly_dark",
            showlegend=False,
            height=350
        )

        st.plotly_chart(
            fig2,
            use_container_width=True
        )

    else:
        st.info("No resource utilization data available.")


    # --------------------------------------------------
    # FINAL OPTIMIZED SCHEDULE
    # --------------------------------------------------

    st.markdown(
        '<div class="section-title">'
        '📝 Final Optimized Schedule'
        '</div>',
        unsafe_allow_html=True
    )

    final_rows = []

    for item in optimized_plan:

        task = next(
            t for t in tasks
            if t["task_id"] == item["task_id"]
        )

        final_rows.append({
            "Task ID": item["task_id"],
            "Assigned Resource": item["res_id"],
            "Start Time": item["start"],
            "End Time": item["end"],
            "Duration": item["end"] - item["start"],
            "Deadline": task["ddl"],
            "Status": (
                "On Time"
                if item["end"] <= task["ddl"]
                else "Late"
            )
        })

    final_df = pd.DataFrame(final_rows)

    st.dataframe(
        final_df,
        use_container_width=True,
        hide_index=True
    )

    csv_data = final_df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="⬇ Download Optimized Schedule CSV",
        data=csv_data,
        file_name="optimized_schedule.csv",
        mime="text/csv"
    )


# --------------------------------------------------
# SCHEDULING HISTORY
# --------------------------------------------------

st.markdown("---")

st.markdown(
    '<div class="section-title">'
    '🗄️ Scheduling History'
    '</div>',
    unsafe_allow_html=True
)

try:

    history = get_recent_runs(limit=10)

    if history:

        history_df = pd.DataFrame([
            {
                "Run ID": item["id"],
                "Engine": item["engine"],
                "Objective": item["objective"],
                "Status": item["status"],
                "Created At": item["created_at"]
            }
            for item in history
        ])

        st.dataframe(
            history_df,
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info(
            "No scheduling history available yet."
        )

except Exception as error:

    st.warning(
        f"Unable to load scheduling history: {error}"
    )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown("---")

st.markdown(
    """
    <div style="
        text-align:center;
        color:#cbd5e1;
        padding:20px;
    ">
        <b>Task Scheduler Optimization System</b><br>
        Intelligent Scheduling | Greedy Heuristic | Google OR-Tools CP-SAT
        <br><br>
        Built with Python, Streamlit, Plotly and SQLite
    </div>
    """,
    unsafe_allow_html=True
)