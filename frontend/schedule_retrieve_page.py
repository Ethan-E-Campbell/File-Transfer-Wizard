"""
Codeunit: schedule_retrieve_page.py
Author: Ethan Campbell
Date: 28-Mar-2026
Description: Frontend page.
look for files on schedule and retrieve them automatically
"""

import streamlit as st
from datetime import datetime
from croniter import croniter
from backend.db import insert_schedule_retrieve_data
from backend.db import create_table

pgp_key_selected = None
cron_expression = ""
cron_is_valid = False
external_endpoint = ""

st.write("Welcome to the schedule retrieve page!")
create_table()

st.write("Please provide the following information.")

file_path = st.text_input(
    "Please provide the file path of the directory you would like to monitor."
)
pgp_or_not = st.selectbox(
    "Would you like to use PGP encryption?", ["Yes", "No"], index=0
)
if pgp_or_not == "Yes":
    pgp_key_selected = st.text_input(
        "Please provide the PGP key you would like to use for encryption."
    )

external_endpoint = st.text_input(
    "Please provide the external endpoint you would like to retrieve files from."
)

schedule_type = st.selectbox(
    "Schedule type",
    ["Every minute", "Hourly", "Daily", "Weekly", "Monthly", "Custom"],
)

if schedule_type == "Every minute":
    cron_expression = "* * * * *"

elif schedule_type == "Hourly":
    cron_expression = "0 * * * *"

elif schedule_type == "Daily":
    hour = st.number_input("Hour", 0, 23, 9)
    minute = st.number_input("Minute", 0, 59, 0)
    cron_expression = f"{minute} {hour} * * *"

elif schedule_type == "Weekly":
    weekday = st.selectbox(
        "Day",
        [
            ("Monday", "1"),
            ("Tuesday", "2"),
            ("Wednesday", "3"),
            ("Thursday", "4"),
            ("Friday", "5"),
            ("Saturday", "6"),
            ("Sunday", "0"),
        ],
        format_func=lambda choice: choice[0],
    )
    hour = st.number_input("Hour", 0, 23, 9)
    minute = st.number_input("Minute", 0, 59, 0)
    cron_expression = f"{minute} {hour} * * {weekday[1]}"

elif schedule_type == "Monthly":
    day = st.number_input("Day of month", 1, 31, 1)
    hour = st.number_input("Hour", 0, 23, 9)
    minute = st.number_input("Minute", 0, 59, 0)
    cron_expression = f"{minute} {hour} {day} * *"

else:
    minute = st.text_input("Minute", value="0")
    hour = st.text_input("Hour", value="9")
    day = st.text_input("Day of month", value="*")
    month = st.text_input("Month", value="*")
    weekday = st.text_input("Day of week", value="*")
    cron_expression = f"{minute} {hour} {day} {month} {weekday}".strip()

cron_expression = cron_expression.strip()
st.write("Generated cron expression")
st.code(cron_expression)

if not cron_expression:
    st.error("A cron expression is required.")
else:
    try:
        cron_is_valid = croniter.is_valid(cron_expression)
        if not cron_is_valid:
            st.error("Invalid cron expression. Please check all five fields.")
        else:
            next_runs = croniter(cron_expression, datetime.now())
            run_times = [next_runs.get_next(datetime) for _ in range(5)]

            st.write("Next 5 runs")
            for run_time in run_times:
                st.write(run_time.strftime("%Y-%m-%d %H:%M:%S"))
    except (TypeError, ValueError) as error:
        st.error(f"Invalid cron expression: {error}")

if st.button("Add Schedule", key="add_schedule_submit"):
    missing_selections = []

    if not file_path or not file_path.strip():
        missing_selections.append("file path")

    if not external_endpoint or not external_endpoint.strip():
        missing_selections.append("external endpoint")

    if pgp_or_not == "Yes" and (
        not pgp_key_selected or not pgp_key_selected.strip()
    ):
        missing_selections.append("PGP key")

    if not cron_expression:
        missing_selections.append("cron expression")

    if missing_selections:
        st.error(
            "Please provide the following: "
            + ", ".join(missing_selections)
            + "."
        )
    elif not cron_is_valid:
        st.error("Please correct the cron expression before saving.")
    else:
        result = insert_schedule_retrieve_data(
            file_path.strip(),
            pgp_key_selected.strip() if pgp_key_selected else None,
            cron_expression,
            external_endpoint.strip()
        )

        if result == "insertion ok":
            st.success("Your expected file retrieve schedule has been saved!")
        else:
            st.error(
                "An error occurred during insertion of file retrieve schedule: "
                + str(result)
            )