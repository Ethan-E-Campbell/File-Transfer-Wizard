# File Transfer Wizard (FTW)

[![Tests and lint](https://github.com/Ethan-E-Campbell/File-Transfer-Wizard/actions/workflows/python-app.yml/badge.svg)](https://github.com/Ethan-E-Campbell/File-Transfer-Wizard/actions/workflows/python-app.yml)
[![Python 3.11](https://img.shields.io/badge/python-3.10-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)


## What is File Transfer Wizard?
A utility to encrypt and send files between systems.


## Installation
For now, clone and run the code with this command:
```bash
python3 -m streamlit run frontend/app.py
```

To run the API:
```bash
python -m uvicorn api.main:app --reload
```

The health endpoint is available at `http://127.0.0.1:8000/health`.

## Dependencies
Here is a list of dependencies that the system uses:
streamlit
gnupg
paramiko

## How to use
Run the streamlit app, then select your preferred option from the sidebar.
