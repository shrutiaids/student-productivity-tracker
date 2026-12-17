
import streamlit as st
import pandas as pd
import sqlite3
from datetime import date, datetime, timedelta
from pathlib import Path

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Student Productivity Tracker",
    page_icon="📚",
    layout="wide"
)

# ==========================================
# 2. DATABASE CONNECTION
# ==========================================

BASE_DIR = Path(__file__).resolve().parent
DB_FILE = BASE_DIR / "productivity.db"


def get_connection():
    return sqlite3.connect(DB_FILE)


def create_database():

    with get_connection() as conn:

        cursor = conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                completed INTEGER DEFAULT 0
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS study_sessions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                subject TEXT NOT NULL,
                hours REAL NOT NULL,
                study_date TEXT NOT NULL
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS settings (
                setting_key TEXT PRIMARY KEY,
                setting_value TEXT NOT NULL
            )
        """)

        cursor.execute("""
            INSERT OR IGNORE INTO settings
            (setting_key, setting_value)
            VALUES ('daily_goal', '2')
        """)

        conn.commit()


create_database()


# ==========================================
# 3. TASK MANAGER FUNCTIONS
# ==========================================

def add_task(title):

    with get_connection() as conn:

        conn.execute(
            "INSERT INTO tasks (title) VALUES (?)",
            (title,)
        )


def get_tasks():

    with get_connection() as conn:

        return pd.read_sql_query(
            "SELECT * FROM tasks ORDER BY id DESC",
            conn
        )


def complete_task(task_id):

    with get_connection() as conn:

        conn.execute(
            "UPDATE tasks SET completed = 1 WHERE id = ?",
            (task_id,)
        )


def delete_task(task_id):

    with get_connection() as conn:

        conn.execute(
            "DELETE FROM tasks WHERE id = ?",
            (task_id,)
        )


# ==========================================
# 4. STUDY TRACKER FUNCTIONS
# ==========================================

def add_study_session(subject, hours, study_date):

    with get_connection() as conn:

        conn.execute(
            """
            INSERT INTO study_sessions
            (subject, hours, study_date)
            VALUES (?, ?, ?)
            """,
            (subject, hours, study_date.isoformat())
        )


def get_study_sessions():

    with get_connection() as conn:

        return pd.read_sql_query(
            "SELECT * FROM study_sessions ORDER BY study_date DESC, id DESC",
            conn
        )


def delete_study_session(session_id):

    with get_connection() as conn:

        conn.execute(
            "DELETE FROM study_sessions WHERE id = ?",
            (session_id,)
        )


# ==========================================
# 5. DAILY GOAL FUNCTIONS
# ==========================================

def get_daily_goal():

    with get_connection() as conn:

        result = conn.execute(
            """
            SELECT setting_value FROM settings
            WHERE setting_key = 'daily_goal'
            """
        ).fetchone()

        return float(result[0])


def save_daily_goal(goal):

    with get_connection() as conn:

        conn.execute(
            """
            UPDATE settings
            SET setting_value = ?
            WHERE setting_key = 'daily_goal'
            """,
            (str(goal),)
        )


# ==========================================
# 6. LOAD DATA
# ==========================================

tasks = get_tasks()
study_data = get_study_sessions()

study_data["study_date"] = pd.to_datetime(
    study_data["study_date"],
    errors="coerce"
)

# ==========================================
# 7. SIDEBAR NAVIGATION
# ==========================================

st.sidebar.title("📚 Productivity Tracker")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Task Manager",
        "Study Tracker",
        "Analytics",
        "Settings"
    ]
)

st.sidebar.divider()

st.sidebar.caption("Stay consistent. Keep improving!")


# ==========================================
# 8. DASHBOARD
# ==========================================

if page == "Dashboard":

    st.title("📊 My Productivity Dashboard")

    st.write("Welcome! Track your tasks and study progress.")

    total_tasks = len(tasks)

    completed_tasks = (
        int(tasks["completed"].sum())
        if not tasks.empty else 0
    )

    pending_tasks = total_tasks - completed_tasks

    total_hours = (
        float(study_data["hours"].sum())
        if not study_data.empty else 0
    )

    today_hours = (
        float(
            study_data.loc[
                study_data["study_date"].dt.date == date.today(),
                "hours"
            ].sum()
        )
        if not study_data.empty else 0
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Tasks", total_tasks)

    col2.metric("Completed", completed_tasks)

    col3.metric("Pending", pending_tasks)

    col4.metric("Study Hours", f"{total_hours:.1f}")

    st.divider()

    st.subheader("Today's Study Progress")

    goal = get_daily_goal()

    progress = min(today_hours / goal, 1.0) if goal > 0 else 0

    st.progress(progress)

    st.write(
        f"You studied {today_hours:.1f} / {goal:.1f} hours today."
    )

    st.subheader("Recent Study Sessions")

    if not study_data.empty:

        st.dataframe(
            study_data.head(5),
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info("No study sessions recorded yet.")

    st.subheader("Your Tasks")

    if not tasks.empty:

        st.dataframe(
            tasks[["title", "completed"]],
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info("You haven't added any tasks yet.")


# ==========================================
# 9. TASK MANAGER
# ==========================================

elif page == "Task Manager":

    st.title("✅ Task Manager")

    st.subheader("Add a New Task")

    with st.form("add_task_form"):

        task_title = st.text_input(
            "Enter your task"
        )

        submitted = st.form_submit_button("Add Task")

        if submitted:

            if task_title.strip():

                add_task(task_title.strip())

                st.success("Task added successfully!")

                st.rerun()

            else:

                st.warning("Please enter a task.")

    st.divider()

    tasks = get_tasks()

    total = len(tasks)

    completed = (
        int(tasks["completed"].sum())
        if total > 0 else 0
    )

    pending = total - completed

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Tasks", total)

    col2.metric("Completed", completed)

    col3.metric("Pending", pending)

    st.subheader("All Tasks")

    if tasks.empty:

        st.info("No tasks available.")

    else:

        for _, task in tasks.iterrows():

            col1, col2, col3 = st.columns([5, 2, 1])

            with col1:

                if task["completed"]:

                    st.markdown(
                        f"~~{task['title']}~~"
                    )

                else:

                    st.write(task["title"])

            with col2:

                if not task["completed"]:

                    if st.button(
                        "Complete",
                        key=f"complete_{task['id']}"
                    ):

                        complete_task(int(task["id"]))

                        st.rerun()

                else:

                    st.success("Completed")

            with col3:

                if st.button(
                    "🗑️",
                    key=f"delete_task_{task['id']}"
                ):

                    delete_task(int(task["id"]))

                    st.rerun()


# ==========================================
# 10. STUDY TRACKER
# ==========================================

elif page == "Study Tracker":

    st.title("📚 Study Tracker")

    st.subheader("Add Study Session")

    with st.form("study_form"):

        subject = st.selectbox(
            "Select Subject",
            [
                "Python",
                "DSA",
                "Mathematics",
                "Operating System",
                "OOP",
                "Database Management",
                "Other"
            ]
        )

        study_date = st.date_input(
            "Select Date",
            value=date.today(),
            max_value=date.today()
        )

        hours = st.number_input(
            "Study Hours",
            min_value=0.0,
            max_value=24.0,
            value=1.0,
            step=0.5
        )

        submitted = st.form_submit_button(
            "Save Study Session"
        )

        if submitted:

            if hours > 0:

                add_study_session(
                    subject,
                    hours,
                    study_date
                )

                st.success("Study session saved!")

                st.rerun()

            else:

                st.warning("Enter study hours greater than zero.")

    st.divider()

    study_data = get_study_sessions()

    total_hours = (
        float(study_data["hours"].sum())
        if not study_data.empty else 0
    )

    st.metric(
        "Total Study Hours",
        f"{total_hours:.1f} hours"
    )

    st.subheader("Study History")

    if study_data.empty:

        st.info("No study sessions available.")

    else:

        st.dataframe(
            study_data,
            use_container_width=True,
            hide_index=True
        )

        selected_session = st.selectbox(
            "Select session to delete",
            study_data["id"].tolist(),
            format_func=lambda x: (
                f"Session {x} - "
                + str(
                    study_data.loc[
                        study_data["id"] == x,
                        "subject"
                    ].iloc[0]
                )
            )
        )

        if st.button("Delete Selected Session"):

            delete_study_session(
                int(selected_session)
            )

            st.success("Session deleted.")

            st.rerun()


# ==========================================
# 11. ANALYTICS
# ==========================================

elif page == "Analytics":

    st.title("📈 Productivity Analytics")

    tasks = get_tasks()

    study_data = get_study_sessions()

    total_tasks = len(tasks)

    completed_tasks = (
        int(tasks["completed"].sum())
        if total_tasks > 0 else 0
    )

    completion_percentage = (
        completed_tasks / total_tasks * 100
        if total_tasks > 0 else 0
    )

    total_hours = (
        float(study_data["hours"].sum())
        if not study_data.empty else 0
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Tasks", total_tasks)

    col2.metric(
        "Task Completion",
        f"{completion_percentage:.1f}%"
    )

    col3.metric(
        "Total Study Hours",
        f"{total_hours:.1f}"
    )

    st.divider()

    if total_tasks > 0:

        st.subheader("Task Completion")

        st.progress(
            completion_percentage / 100
        )

        st.write(
            f"{completed_tasks} out of {total_tasks} tasks completed."
        )

    # Subject-wise analysis

    st.subheader("Subject-wise Study Analysis")

    if not study_data.empty:

        subject_analysis = (
            study_data.groupby("subject")["hours"]
            .sum()
            .sort_values(ascending=False)
        )

        st.bar_chart(subject_analysis)

        st.dataframe(
            subject_analysis.reset_index(),
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info("Add study sessions to see subject analysis.")

    # Weekly report

    st.divider()

    st.subheader("Weekly Study Report")

    if not study_data.empty:

        today = pd.Timestamp(date.today())

        week_start = today - pd.Timedelta(days=6)

        weekly_data = study_data[
            (study_data["study_date"] >= week_start)
            & (study_data["study_date"] < today + pd.Timedelta(days=1))
        ].copy()

        weekly_data["day"] = (
            weekly_data["study_date"].dt.strftime("%a")
        )

        weekly_report = (
            weekly_data.groupby("day")["hours"].sum()
        )

        all_days = pd.date_range(
            start=week_start,
            end=today,
            freq="D"
        ).strftime("%a")

        weekly_report = weekly_report.reindex(
            all_days,
            fill_value=0
        )

        st.bar_chart(weekly_report)

        st.metric(
            "Last 7 Days",
            f"{weekly_data['hours'].sum():.1f} hours"
        )

    else:

        st.info("No weekly data available.")

    # Monthly report

    st.subheader("Monthly Study Report")

    if not study_data.empty:

        today = pd.Timestamp(date.today())

        monthly_data = study_data[
            (study_data["study_date"].dt.month == today.month)
            & (study_data["study_date"].dt.year == today.year)
        ]

        monthly_total = monthly_data["hours"].sum()

        st.metric(
            "Current Month Study Hours",
            f"{monthly_total:.1f}"
        )

        if not monthly_data.empty:

            monthly_data = monthly_data.copy()

            monthly_data["day"] = (
                monthly_data["study_date"].dt.day
            )

            monthly_report = (
                monthly_data.groupby("day")["hours"].sum()
            )

            st.line_chart(monthly_report)

    else:

        st.info("No monthly data available.")


# ==========================================
# 12. SETTINGS AND PRODUCTIVITY FEATURES
# ==========================================

elif page == "Settings":

    st.title("⚙️ Productivity Settings")

    st.subheader("Daily Study Goal")

    current_goal = get_daily_goal()

    new_goal = st.number_input(
        "Set your daily study goal (hours)",
        min_value=0.5,
        max_value=24.0,
        value=float(current_goal),
        step=0.5
    )

    if st.button("Save Daily Goal"):

        save_daily_goal(new_goal)

        st.success("Daily goal updated!")

        st.rerun()

    st.divider()

    st.subheader("Study Streak")

    study_data = get_study_sessions()

    if not study_data.empty:

        studied_dates = set(
            pd.to_datetime(
                study_data["study_date"]
            ).dt.date
        )

        current_date = date.today()

        if current_date not in studied_dates:

            current_date -= timedelta(days=1)

        streak = 0

        while current_date in studied_dates:

            streak += 1

            current_date -= timedelta(days=1)

        st.metric(
            "Current Study Streak",
            f"{streak} days 🔥"
        )

    else:

        st.metric("Current Study Streak", "0 days")

    st.divider()

    st.subheader("Weekly Goal Progress")

    study_data = get_study_sessions()

    today = date.today()

    week_start = today - timedelta(days=6)

    if not study_data.empty:

        study_dates = pd.to_datetime(
            study_data["study_date"]
        ).dt.date

        weekly_hours = study_data.loc[
            (study_dates >= week_start)
            & (study_dates <= today),
            "hours"
        ].sum()

    else:

        weekly_hours = 0

    weekly_goal = current_goal * 7

    weekly_progress = min(
        weekly_hours / weekly_goal,
        1.0
    )

    st.progress(weekly_progress)

    st.write(
        f"Weekly progress: {weekly_hours:.1f} / "
        f"{weekly_goal:.1f} hours"
    )

    st.write(
        f"Goal completion: {weekly_progress * 100:.1f}%"
    )

    st.caption(
        "Your weekly goal is calculated using seven times your daily goal."
    )

# ==========================================
# END OF APPLICATION
# ==========================================
