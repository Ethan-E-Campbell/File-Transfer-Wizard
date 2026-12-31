"""
Codeunit: file_watch_report.py
Author: Ethan Campbell
Date: 28-Mar-2026
Description: Query SQLite database to deliver a report of configured
             file watchers.
"""

import pandas as pd
import streamlit as st
from backend.db import retrieve_schedule_send_data
file_watch_data = None

try:
    file_watch_data = retrieve_schedule_send_data()

except Exception as e:
    if "no such table" in str(e):
        st.error("No file watchers are configured. "
                 "Please add a file watcher first.")
    else:
        st.error(f"Error retrieving data from the database: {e}")
if file_watch_data is not None:
    try:
        file_watch_dataframe = pd.DataFrame(
            file_watch_data,
            columns=["unique_id",
                     "file_watch_path",
                     "pgp_key",
                     "cron_expression",
                     "external_endpoint",
                     "enabled"],
        )
        st.dataframe(file_watch_dataframe, width="stretch", hide_index=True)
    except Exception as e:
        st.error(f"Error displaying data in the dataframe: {e}")

footer = st.container()
footer.divider()
footer.caption("Ethan Campbell, 2026")
