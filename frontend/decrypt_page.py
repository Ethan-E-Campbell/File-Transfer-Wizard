"""
Codeunit: decrypt_page.py
Author: Ethan Campbell
Date: 28-Mar-2026
Description: Frontend page for decrypting PGP encrypted files.
"""

import requests
import streamlit as st

api_base_url = "http://localhost:8000/v1"


@st.cache_data(ttl=30)
def list_keys_helper() -> list[str]:
    response = requests.get(f"{api_base_url}/keys", timeout=5)
    response.raise_for_status()
    return response.json()


st.title("Welcome to the decrypt page.")

upload_or_path = st.selectbox("Please upload a file or enter a file path",
                              ["Upload a file", "Enter a file path"])
if upload_or_path == "Enter a file path":
    file_path = st.text_input("Please enter the file path of the file " +
                              "you would like to encrypt.")
elif upload_or_path == "Upload a file":
    uploaded_file = st.file_uploader("Choose a file to upload")
    if uploaded_file is not None:
        bytes_data = uploaded_file.getvalue()
        file_name = uploaded_file.name


try:
    keys = list_keys_helper()
except requests.RequestException as error:
    st.error(f"Could not load keys from the API: {error}")
    st.stop()

if not keys:
    st.info("No keys are available.")
    st.stop()

selection = st.selectbox("What key would you like to use for decryption?", keys)
key_id = selection.split("(")[-1].strip(")")

output_file_name_with_ext = st.text_input("Please give a name for the " +
                                          "decrypted file. Include extention)")
output_path = st.text_input("Please enter file path where you want " +
                            "your decrypted file." +
                            " If left blank, the file will be saved " +
                            "in an output folder.")

if st.button("Decrypt file", key="file_decrypt_submit"):
    try:
        response = requests.post(f"{api_base_url}/decrypt_file", json={
            "file_data": file_path if upload_or_path ==
            "Enter a file path" else bytes_data,
            "key_id": key_id,
            "output_file_name_with_ext": output_file_name_with_ext,
            "output_path": output_path
        })
    except requests.RequestException as e:
        st.error(f"Error occurred while decrypting file: {e}")
    else:
        if response.status_code == 200:
            st.write(response.json())
            st.write("Your file has been decrypted successfully!")
        else:
            st.error("Failed to decrypt file.")

    if response.json().get("status") == "decryption ok":
        st.success("Your file has been decrypted successfully! " +
                   "Here is the full file path:"
                   + response.json().get("output_file_path"))
    else:
        st.error("An error occurred during decryption: " + str(response.json().get("error")))


footer = st.container()
footer.divider()
footer.caption("Ethan Campbell, 2026")
