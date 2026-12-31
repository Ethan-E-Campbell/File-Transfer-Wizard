"""
Codeunit: schedule_retrieve_report.py
Author: Ethan Campbell
Date: 28-Mar-2026
Description: Query SQLite database to deliver a report of configured
             schedule retrieve entries.
"""

import pandas as pd
import streamlit as st
from backend.db import retrieve_schedule_retrieve_data
file_retrieve_data = None

try:
    file_retrieve_data = retrieve_schedule_retrieve_data()

except Exception as e:
    if "no such table" in str(e):
        st.error("No file retrieve schedules are configured. "
                 "Please add a file retrieve schedule first.")
    else:
        st.error(f"Error retrieving data from the database: {e}")
if file_retrieve_data is not None:
    try:
        file_retrieve_dataframe = pd.DataFrame(
            file_retrieve_data,
            columns=["unique_id",
                     "file_retrieve_path",
                     "pgp_key",
                     "cron_expression",
                     "external_endpoint",
                     "enabled"],
        )
        st.dataframe(file_retrieve_dataframe, width="stretch", hide_index=True)
    except Exception as e:
        st.error(f"Error displaying data in the dataframe: {e}")

footer = st.container()
footer.divider()
footer.caption("Ethan Campbell, 2026")
