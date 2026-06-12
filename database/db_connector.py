import sqlite3
import pandas as pd

DB_PATH = "database/db.sqlite3"

# -------------------------------
# CONNECT TO DATABASE
# -------------------------------
def get_connection():
    conn = sqlite3.connect(DB_PATH)
    return conn

# -------------------------------
# CREATE TABLES
# -------------------------------
def create_tables():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS churn_logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        age INTEGER,
        income REAL,
        spending REAL,
        prediction TEXT,
        probability REAL
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS recommendations (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        customer_id INTEGER,
        cluster INTEGER,
        recommendation TEXT
    )
    """)

    conn.commit()
    conn.close()

# -------------------------------
# INSERT CHURN RESULT
# -------------------------------
def insert_churn_log(age, income, spending, prediction, probability):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO churn_logs (age, income, spending, prediction, probability)
        VALUES (?, ?, ?, ?, ?)
    """, (age, income, spending, prediction, probability))

    conn.commit()
    conn.close()

# -------------------------------
# INSERT RECOMMENDATION
# -------------------------------
def insert_recommendation(customer_id, cluster, recommendation):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO recommendations (customer_id, cluster, recommendation)
        VALUES (?, ?, ?)
    """, (customer_id, cluster, recommendation))

    conn.commit()
    conn.close()

# -------------------------------
# FETCH DATA
# -------------------------------
def get_churn_logs():
    conn = get_connection()
    df = pd.read_sql_query("SELECT * FROM churn_logs", conn)
    conn.close()
    return df