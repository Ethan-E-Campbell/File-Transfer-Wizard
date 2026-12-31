"""
Codeunit: db.py
Author: Ethan Campbell
Date: 28-Mar-2026
Description: SQLite database for any scheduled file watch, file send, or file retrieve tasks.
"""
import os
import sqlite3

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
database_dir = os.path.join(BASE_DIR, 'db')
database_path = os.path.join(database_dir, 'filewatch.db')

os.makedirs(database_dir, exist_ok=True)


def create_table():
    conn = sqlite3.connect(database_path)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS file_watch (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            file_path TEXT NOT NULL,
            pgp_key TEXT,
            cron_expression TEXT,
            external_endpoint TEXT,
            enabled DEFAULT TRUE
        );
    ''')
    conn.commit()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS schedule_send (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            file_path TEXT NOT NULL,
            pgp_key TEXT,
            cron_expression TEXT NOT NULL,
            external_endpoint TEXT,
            enabled DEFAULT TRUE
        );
    ''')
    conn.commit()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS schedule_retrieve (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            file_path TEXT NOT NULL,
            pgp_key TEXT,
            cron_expression TEXT NOT NULL,
            external_endpoint TEXT,
            enabled DEFAULT TRUE
        );
    ''')
    conn.commit()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS schedule_run_report (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            run_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            result TEXT NOT NULL,
            next_run_time TIMESTAMP,
            file_path TEXT NOT NULL,
            pgp_key TEXT,
            external_endpoint TEXT
        );
    ''')
    conn.commit()
    conn.close()


def insert_file_watch_data(file_path, pgp_key):
    conn = sqlite3.connect(database_path)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO file_watch (file_path, pgp_key)
        VALUES (?, ?);
    ''', (file_path, pgp_key))
    conn.commit()
    conn.close()
    if cursor.rowcount > 0:
        return "insertion ok"
    else:
        return "insertion failed"


def insert_schedule_retrieve_data(file_path, pgp_key, cron_expression, external_endpoint):
    conn = sqlite3.connect(database_path)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO schedule_retrieve (file_path, pgp_key, cron_expression, external_endpoint)
        VALUES (?, ?, ?, ?);
    ''', (file_path, pgp_key, cron_expression, external_endpoint))
    conn.commit()
    conn.close()
    if cursor.rowcount > 0:
        return "insertion ok"
    else:
        return "insertion failed"


def insert_schedule_send_data(file_path, pgp_key, cron_expression, external_endpoint):
    conn = sqlite3.connect(database_path)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO schedule_send (file_path, pgp_key, cron_expression, external_endpoint)
        VALUES (?, ?, ?, ?);
    ''', (file_path, pgp_key, cron_expression, external_endpoint))
    conn.commit()
    conn.close()
    if cursor.rowcount > 0:
        return "insertion ok"
    else:
        return "insertion failed"


def retrieve_file_watch_data():
    conn = sqlite3.connect(database_path)
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM file_watch;')
    data = cursor.fetchall()
    conn.close()
    return data


def retrieve_schedule_retrieve_data():
    conn = sqlite3.connect(database_path)
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM schedule_retrieve;')
    data = cursor.fetchall()
    conn.close()
    return data


def retrieve_schedule_send_data():
    conn = sqlite3.connect(database_path)
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM schedule_send;')
    data = cursor.fetchall()
    conn.close()
    return data
