"""
Codeunit: app.py
Author: Ethan Campbell
Date: 28-Mar-2026
Description: Starts the app.
Always call first: "python3 -m streamlit run frontend/app.py"
"""

import sys
from pathlib import Path

import streamlit as st

workspace_root = Path(__file__).resolve().parent.parent
frontend_dir = Path(__file__).resolve().parent

for candidate in (workspace_root, frontend_dir):
    candidate_str = str(candidate)
    if candidate_str not in sys.path:
        sys.path.insert(0, candidate_str)


def page_path(filename: str) -> str:
    return str((frontend_dir / filename).resolve())


home = st.Page(page_path("main_page.py"), title="Home", icon="🏠")
encrypt_page = st.Page(page_path("encrypt_page.py"),
                       title="Encrypt a file", icon="🔐")
decrypt_page = st.Page(page_path("decrypt_page.py"),
                       title="Decrypt a file", icon="🔓")
send_page = st.Page(page_path("send_page.py"),
                    title="Send file", icon="📤")
create_keys_page = st.Page(page_path("create_keys_page.py"),
                           title="Create PGP or SSH key pair", icon="🗝️")
schedule_send_page = st.Page(page_path("schedule_send_page.py"),
                        title="Schedule an outbound send transfer", icon="📅")
filewatch_page = st.Page(page_path("filewatch_page.py"),
                         title="Watch for Files and Send", icon="👀")
import_keys = st.Page(page_path("import_keys.py"),
                      title="Import PGP keys", icon="📥")
schedule_send_report = st.Page(page_path("schedule_send_report.py"),
                               title="View Scheduled Outbound Send Transfers", icon="📋")
filewatch_report = st.Page(page_path("filewatch_report.py"),
                           title="View File Watch Reports", icon="📋")
schedule_retrieve_report = st.Page(page_path("schedule_retrieve_report.py"),
                                   title="View Scheduled Inbound Retrieve Transfers", icon="📋")
schedule_retrieve_page = st.Page(page_path("schedule_retrieve_page.py"),
                        title="Schedule an inbound retrieve transfer", icon="📅")
pg = st.navigation({
    "Home": [home],
    "Adhoc File operations": [encrypt_page, decrypt_page, send_page],
    "Keys": [create_keys_page, import_keys],
    "Schedule outbound transfers": [schedule_send_page, schedule_send_report],
    "Schedule inbound transfers": [schedule_retrieve_page, schedule_retrieve_report],
    "File watching": [filewatch_page, filewatch_report],
})

pg.run()
