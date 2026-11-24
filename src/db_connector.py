"""
    Group 79 - Mewvies
    CS340 Project Step 3, Fall 2026
    Felix Chavez and Edgar Montalvo Macuixtle
    Date: 11-05-2026

    db_connector.py:
    Creates and closes connections with the mewvies_database.

    Citation: Code was adapted from Week 5: Advanced SQL Assignment. Error
            handling was added for connectiong to database.


    Curry, M. (November 2026). CS340 Fall 2026
    Canvas: Advanced SQL Assignment (on Gradescope) [Course material].

"""

import mysql.connector


def create_connection():
    conn = None
    cursor = None

    try:
        # replace with your actual DB credentials
        conn = mysql.connector.connect(
            host='localhost',
            user='root',
            password='0nepunch',
            database='mewvies_database'
        )

        if conn.is_connected():
            cursor = conn.cursor()
            return conn, cursor

    except mysql.connector.Error as e:
        print("Error connecting to mewvies_database: ", e)

    # Close any resources that were created before the error
    if cursor is not None:
        cursor.close()

    if conn is not None and conn.is_connected():
        conn.close()

    return None, None


def close_connection(conn, cursor):
    try:
        cursor.close()
        conn.close()
    except mysql.connector.Error as e:
        print("Error closing database connection:", e)
