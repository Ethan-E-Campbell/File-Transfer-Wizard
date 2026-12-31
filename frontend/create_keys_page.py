"""
Codeunit: main_page.py
Author: Ethan Campbell
Date: 28-Mar-2026
Description: Frontend page for creating PGP and SSH key pairs.
"""
import requests
import streamlit as st


api_base_url = "http://localhost:8000/v1"
st.write("welcome to the key creation page.")
pgp_or_ssh = st.selectbox("Are you creating a PGP or SSH key pair?",
                          ["PGP", "SSH"])

if pgp_or_ssh == "PGP":

    st.write("You have selected to create a PGP key pair.")
    key_type = st.selectbox("What Key Type would you like to " +
                            "use for your PGP key pair?",
                            ["RSA", "DSA"],
                            index=0)
    key_length = st.selectbox("What Key Length would you like to " +
                              "use for your PGP key pair?",
                              [1024, 2048, 4096],
                              index=1)
    name_email = st.text_input("What Name-Email would you like to " +
                               "use for your PGP key pair?")
    name_real = st.text_input("What Name-Real would you like to " +
                              "use for your PGP key pair?")
    if st.button("Submit", key="pgp_key_submit"):
        if not name_email.strip():
            st.error("Please enter a Name-Email before submitting.")
        else:
            try:
                response = requests.post(f"{api_base_url}/create_pgp_key_pair", json={
                    "key_type": key_type,
                    "key_length": key_length,
                    "name_email": name_email,
                    "name_real": name_real
                })
            except requests.RequestException as e:
                st.error(f"Error occurred while creating PGP key pair: {e}")
            else:
                if response.status_code == 200:
                    st.write(response.json())
                    st.write("Your PGP key pair has been created successfully!")
                else:
                    st.error("Failed to create PGP key pair.")

if pgp_or_ssh == "SSH":

    st.write("You have selected to create a SSH key pair.")
    ssh_key_name = st.text_input("What do you wish for the SSH " +
                                "Key Pair file names to be?")

    if st.button("Submit", key="ssh_key_submit"):
        try:
            response = requests.post(f"{api_base_url}/create_ssh_key_pair", json={"key_name": ssh_key_name})
        except requests.RequestException as e:
            st.error(f"Error occurred while creating SSH key pair: {e}")
        else:
            if response.status_code == 200:
                st.write(response.json())
                st.write("Your SSH key pair has been created successfully!")
            else:
                st.error("Failed to create SSH key pair.")

footer = st.container()
footer.divider()
footer.caption("Ethan Campbell, 2026")
