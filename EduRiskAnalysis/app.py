import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="EduRisk Analytics - Lab 05",
    page_icon="🎓",
    layout="wide"
)

def load_student_data():
    try:
        data = pd.read_csv("students.csv")
        return data
    except FileNotFoundError:
        st.error(
            "students.csv was not found. Please place it in the same folder as app.py."
        )
        st.stop()
student_df = load_student_data()

# Risk colors: High = red, Medium = yellow, Low = green
RISK_COLORS = {
    "High Risk": "#E74C3C",
    "Medium Risk": "#F1C40F",
    "Low Risk": "#2ECC71",
}

# ---------- Style helpers ----------
def metric_card_css(dark=False):
    """Gives every st.metric a card background (light by default, dark if dark=True)."""
    if dark:
        card_bg = "linear-gradient(135deg, #1a1a1a 0%, #2b2b2b 100%)"
        card_border = "#444"
        text_color = "#ffffff"
    else:
        card_bg = "linear-gradient(135deg, #ffffff 0%, #e8f0fe 100%)"
        card_border = "#c5d5f5"
        text_color = "#1f2a44"

    st.markdown(
        f"""
        <style>
        div[data-testid="stMetric"] {{
            background: {card_bg};
            border: 1px solid {card_border};
            border-left: 6px solid #4a6cf7;
            border-radius: 12px;
            padding: 16px 20px;
            box-shadow: 0 2px 8px rgba(0, 0, 0, 0.3);
        }}
        div[data-testid="stMetric"] * {{
            color: {text_color} !important;
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def dashboard_background_css():
    """Black background with white text for the Interactive Dashboard page."""
    st.markdown(
        """
        <style>
        .stApp {
            background: #000000;
        }
        .block-container {
            background: #000000;
            border-radius: 16px;
            padding: 2rem 2.5rem;
            margin-top: 1rem;
        }
        .block-container h1, .block-container h2, .block-container h3,
        .block-container h4, .block-container p, .block-container label,
        .block-container span, .block-container li,
        .block-container div[data-testid="stMarkdownContainer"] * {
            color: #ffffff !important;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def student_data_css():
    """Moves the Student Data heading higher on the page."""
    st.markdown(
        """
        <style>
        .block-container {
            padding-top: 1.5rem !important;
        }
        .block-container h1 {
            padding-top: 0 !important;
            margin-top: 0 !important;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


HEADER_COLORS = ["#4a6cf7", "#8e44ad", "#16a085", "#e67e22", "#2980b9", "#34495e"]


def render_colored_table(df):
    """Shows a dataframe with a different color for each column header,
    and Risk Level cells colored to match the chart colors."""

    def color_risk(value):
        color = RISK_COLORS.get(value, "")
        text = "#1f2a44" if value == "Medium Risk" else "white"
        return f"background-color: {color}; color: {text}; font-weight: bold; text-align: center;"

    styler = df.style.map(color_risk, subset=["Risk Level"]).hide(axis="index")

    # One header color per column
    header_styles = [
        {
            "selector": f"th.col_heading.col{i}",
            "props": [
                ("background-color", HEADER_COLORS[i % len(HEADER_COLORS)]),
                ("color", "white"),
                ("padding", "10px 14px"),
                ("text-align", "left"),
            ],
        }
        for i in range(len(df.columns))
    ]
    styler = styler.set_table_styles(header_styles, overwrite=False)

    st.markdown(
        """
        <style>
        .edu-table-wrap {overflow-x: auto; border-radius: 10px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.15);}
        .edu-table-wrap table {border-collapse: collapse; width: 100%;
            background: white; color: #1f2a44;}
        .edu-table-wrap td {padding: 9px 14px; border-bottom: 1px solid #e3e8f5;}
        .edu-table-wrap tr:nth-child(even) td {background-color: #f5f8ff;}
        </style>
        """,
        unsafe_allow_html=True,
    )
    st.markdown(
        f'<div class="edu-table-wrap">{styler.to_html()}</div>',
        unsafe_allow_html=True,
    )


def risk_checker_css():
    st.markdown(
        """
        <style>
        .checker-banner {
            background: linear-gradient(90deg, #4a6cf7 0%, #8e44ad 100%);
            color: white; padding: 18px 24px; border-radius: 12px;
            font-size: 1.8rem; font-weight: 700; margin-bottom: 18px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.2);
        }
        .checker-section {
            background: #4a6cf7; color: white; padding: 8px 16px;
            border-radius: 8px; font-weight: 600; margin: 18px 0 10px 0;
        }
        div[data-testid="stForm"] {
            background: #000000; border: 1px solid #444;
            border-radius: 12px; padding: 20px;
        }
        div[data-testid="stForm"] label,
        div[data-testid="stForm"] label p,
        div[data-testid="stForm"] p {
            color: #ffffff !important;
        }
        div[data-testid="stForm"] div[data-baseweb="input"],
        div[data-testid="stForm"] div[data-baseweb="base-input"],
        div[data-testid="stForm"] input {
            background-color: #000000 !important;
            color: #ffffff !important;
            -webkit-text-fill-color: #ffffff !important;
            caret-color: #ffffff;
        }
        div[data-testid="stForm"] div[data-baseweb="input"] {
            border: 1px solid #888 !important;
            border-radius: 8px;
        }
        div[data-testid="stForm"] button[data-testid="stNumberInputStepUp"],
        div[data-testid="stForm"] button[data-testid="stNumberInputStepDown"] {
            background-color: #1a1a1a !important;
            color: #ffffff !important;
        }
        div[data-testid="stForm"] button svg {
            fill: #ffffff !important;
        }
        .result-card {
            border-radius: 12px; padding: 16px 20px; margin-bottom: 12px;
            background: #f3f7ff; border-left: 6px solid #4a6cf7; color: #1f2a44;
        }
        .result-card .label {font-size: 0.85rem; opacity: 0.7;}
        .result-card .value {font-size: 1.4rem; font-weight: 700;}
        .risk-banner {
            border-radius: 12px; padding: 16px 24px; font-size: 1.4rem;
            font-weight: 700; text-align: center;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


# Step 8: Update student dataset



# Step 9: Add a risk level function
def get_risk_level(score, attendance):
    if score < 60 or attendance < 60:
        return "High Risk"
    elif score < 75 or attendance < 75:
        return "Medium Risk"
    else:
        return "Low Risk"

student_df["Risk Level"] = student_df.apply(
    lambda row: get_risk_level(
        row["Score"],
        row["Attendance"]
    ),
    axis=1
)

# Step 10: Add the risk level column
student_df["Risk Level"] = student_df.apply(
    lambda row: get_risk_level(row["Score"], row["Attendance"]),
    axis=1
)
if "risk_history" not in st.session_state:
    st.session_state["risk_history"] = []
    
total_students = len(student_df)
average_score = student_df["Score"].mean()
average_attendance = student_df["Attendance"].mean()
low_score_students = student_df[student_df["Score"] < 60].shape[0]

# Step 11: Update sidebar Navigation
with st.sidebar:
    st.title("EduRisk Menu")
    selected_page = st.radio(
        "Select Page",
        ["Home", "Dashboard", "Student Data", "Risk Checker", "About"]
    )

# Step 12: Update the home page
if selected_page == "Home":
    st.title("🎓 EduRisk Analytics")
    st.subheader("Interactive Dashboard with Visualization and Filters")
    st.write("Welcome to Lab 05.")
    st.write(
        "In this lab, the app improves the Dashboard page using "
        "grouped summaries, interactive filters, Streamlit charts, and Plotly charts."
    )
    st.success("Lab 05 app is running successfully!")

    if st.button("Click Me"):
        st.snow()
        st.balloons()
        st.write("🎉 You clicked the button!")

# Step 13: Create the Dashboard Page
elif selected_page == "Dashboard":
    st.title("Interactive Student Performance Dashboard")

    st.write(
        "Use filters to explore student performance by course, risk level, "
        "and attendance. The dashboard updates based on your selections."
    )

    st.subheader("Dashboard Filters")

    filter_col1, filter_col2, filter_col3 = st.columns(3)

    with filter_col1:
        course_options = ["All"] + sorted(student_df["Course"].unique())
        selected_course = st.selectbox(
            "Filter by Course",
            course_options
        )

    with filter_col2:
        risk_options = ["All"] + sorted(student_df["Risk Level"].unique())
        selected_risk = st.selectbox(
            "Filter by Risk Level",
            risk_options
        )

    with filter_col3:
        minimum_attendance = st.slider(
            "Minimum Attendance",
            0,
            100,
            0
        )

    filtered_df = student_df.copy()

    if selected_course != "All":
        filtered_df = filtered_df[
            filtered_df["Course"] == selected_course
        ]

    if selected_risk != "All":
        filtered_df = filtered_df[
            filtered_df["Risk Level"] == selected_risk
        ]

    filtered_df = filtered_df[
        filtered_df["Attendance"] >= minimum_attendance
    ]

    if filtered_df.empty:
        st.warning("No students match the selected filters. Please adjust the filters.")

    st.subheader("Filtered Dashboard Metrics")

    filtered_total_students = len(filtered_df)

    if filtered_total_students > 0:
        filtered_average_score = filtered_df["Score"].mean()
        filtered_average_attendance = filtered_df["Attendance"].mean()
        filtered_high_risk_students = filtered_df[
            filtered_df["Risk Level"] == "High Risk"
        ].shape[0]
    else:
        filtered_average_score = 0
        filtered_average_attendance = 0
        filtered_high_risk_students = 0

    metric_col1, metric_col2, metric_col3, metric_col4 = st.columns(4)

    with metric_col1:
        st.metric("Students", filtered_total_students)

    with metric_col2:
        st.metric("Average Score", round(filtered_average_score, 2))

    with metric_col3:
        st.metric(
            "Average Attendance",
            f"{round(filtered_average_attendance, 2)}%"
        )

    with metric_col4:
        st.metric("High Risk", filtered_high_risk_students)

    st.subheader("Course Summary")

    if filtered_total_students > 0:
        course_summary = filtered_df.groupby("Course").agg(
            Students=("Student Name", "count"),
            Average_Score=("Score", "mean"),
            Average_Attendance=("Attendance", "mean"),
            Average_Study_Hours=("Study Hours", "mean")
        ).reset_index()

        st.dataframe(course_summary)
    else:
        st.info("No course summary available for the selected filters.")

    st.subheader("Risk Level Summary")

    if filtered_total_students > 0:
        risk_summary = filtered_df["Risk Level"].value_counts().reset_index()
        risk_summary.columns = ["Risk Level", "Students"]

        st.dataframe(risk_summary)
    else:
        st.info("No risk summary available for the selected filters.")

    st.subheader("Streamlit Charts")

    chart_col1, chart_col2 = st.columns(2)

    with chart_col1:
        st.write("Student Scores")

        if filtered_total_students > 0:
            score_chart = filtered_df.set_index("Student Name")["Score"]
            st.bar_chart(score_chart)
        else:
            st.info("No score chart available.")

    with chart_col2:
        st.write("Students by Course")

        if filtered_total_students > 0:
            course_count = filtered_df["Course"].value_counts()
            st.bar_chart(course_count)
        else:
            st.info("No course count chart available.")

    st.subheader("Interactive Plotly Charts")

    plotly_col1, plotly_col2 = st.columns(2)

    with plotly_col1:
        st.write("Risk Level Distribution")

        if filtered_total_students > 0:
            risk_summary_chart = filtered_df["Risk Level"].value_counts().reset_index()
            risk_summary_chart.columns = ["Risk Level", "Students"]

            fig_risk = px.bar(
                risk_summary_chart,
                x="Risk Level",
                y="Students",
                color="Risk Level",
                title="Risk Level Distribution",
                color_discrete_map={
                    "Low Risk": "#16A34A",
                    "Medium Risk": "#F59E0B",
                    "High Risk": "#DC2626"
                }
            )

            st.plotly_chart(fig_risk, use_container_width=True)
        else:
            st.info("No risk distribution chart available.")

    with plotly_col2:
        st.write("Student Scores by Risk Level")

        if filtered_total_students > 0:
            fig_score = px.bar(
                filtered_df,
                x="Student Name",
                y="Score",
                color="Risk Level",
                title="Student Scores by Risk Level",
                color_discrete_map={
                    "Low Risk": "#16A34A",
                    "Medium Risk": "#F59E0B",
                    "High Risk": "#DC2626"
                }
            )

            st.plotly_chart(fig_score, use_container_width=True)
        else:
            st.info("No score chart available.")

    st.subheader("Filtered Student Records")

    if filtered_total_students > 0:
        st.dataframe(filtered_df)
    else:
        st.info("No student records to display.")

    st.warning(
        "Ethics Reminder: Visualizations should support students and guide "
        "academic support decisions, not label or punish students."
    )
# Step 24: Update the Student Data Page
elif selected_page == "Student Data":
    st.title("Student Data")

    st.write(
        "This page displays and inspects the dataset loaded from students.csv."
    )

    st.subheader("Data Inspection")

    st.write("Rows and Columns:", student_df.shape)

    st.write("Column Names:")
    st.write(student_df.columns.tolist())

    st.write("First 5 Rows:")
    st.dataframe(student_df.head())

    st.subheader("Full Student Dataset")
    st.dataframe(student_df)

# Step 25: Create the Risk Checker Page
elif selected_page == "Risk Checker":
    st.title("Single Student Risk Checker")

    st.write(
        "Enter student information to check risk level. "
        "The result is based on score and attendance."
    )

    st.info(
        "This tool is for academic support. Risk results should help students, "
        "not label or punish them."
    )

    with st.form("risk_checker_form"):
        input_name = st.text_input("Student Name")
        input_score = st.number_input("Score", 0, 100, 50)
        input_attendance = st.number_input("Attendance", 0, 100, 50)

        submitted = st.form_submit_button("Check Risk") 
    if submitted:
        if input_name.strip() == "":
            st.warning("Please enter the student name.")
        else:
            risk_result = get_risk_level(
                input_score,
                input_attendance
            )
        result = {
                "Student Name": input_name.strip(),
                "Score": input_score,
                "Attendance": input_attendance,
                "Risk Level": risk_result
            }
        
        st.session_state["risk_history"].append(result)
        
        if risk_result == "Low Risk":
            st.success("Risk Level: Low Risk")
            st.write("Student appears on track.")
        elif risk_result == "Medium Risk":
            st.warning("Risk Level: Medium Risk")
            st.write("Monitor progress and provide guidance.")
        else:
            st.error("Risk Level: High Risk")
            st.write("Student may need additional support.")
            st.write("Student Name:", input_name.strip())
            st.write("Score:", input_score)
            st.write("Attendance:", input_attendance)
            
    st.subheader("Recent Risk Checks")
    if len(st.session_state["risk_history"]) > 0:
        history_df = pd.DataFrame(
            st.session_state["risk_history"]
        )
        st.dataframe(history_df)

        if st.button("Clear History"):
                st.session_state["risk_history"] = []
                st.success("Risk check history cleared.")

    else:
        st.info("No risk checks yet.")
    
    st.warning(
        "Ethics Reminder: Risk results should be used as guidance for support, "
        "not as final judgment about a student."
    )
# Step 26: Update the About Page
else:
    st.title("About")

    st.write("This app is part of Lab 05.")
    st.write("Course: Web App Development for Data Science")
    st.write("Project Theme: EduRisk Analytics")
    st.write("Topic: Visualization and Interactivity")

    st.info(
        "This version improves the Dashboard page using grouped summaries, "
        "interactive filters, Streamlit charts, and Plotly charts."
    )

    st.warning(
        "Ethics Reminder: Student performance visualizations should be used "
        "responsibly to support learning and student success."
    )