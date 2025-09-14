# ********************************************************
# Name: Kogee Dozier
# Class: CIS261
# Lab: SQLite Phone Database Operations
# ********************************************************

import sqlite3

DB_FILE = "phones.db"

def create_connection():
    """Create a database connection to SQLite"""
    conn = None
    try:
        conn = sqlite3.connect(DB_FILE)
        print("Connection established to", DB_FILE)
    except sqlite3.Error as e:
        print("Error connecting to database:", e)
    return conn

def create_table(conn):
    """Create phone table"""
    try:
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS phone (
                id INTEGER PRIMARY KEY,
                country_code TEXT,
                number TEXT,
                type TEXT
            )
        ''')
        conn.commit()
        print("Table 'phone' created.")
    except sqlite3.Error as e:
        print("Error creating table:", e)

def select_us_numbers(conn):
    """Select and display phone numbers with US country code"""
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM phone WHERE country_code='US'")
        rows = cursor.fetchall()
        print("US Phone Numbers:")
        for row in rows:
            print(row)
    except sqlite3.Error as e:
        print("Error selecting US numbers:", e)

def update_phone_types(conn):
    """Update CELLULAR type to MOBILE"""
    try:
        cursor = conn.cursor()
        cursor.execute("UPDATE phone SET type='MOBILE' WHERE type='CELLULAR'")
        conn.commit()
        print(f"{cursor.rowcount} records updated from CELLULAR to MOBILE.")
    except sqlite3.Error as e:
        print("Error updating phone types:", e)

def delete_xx_records(conn):
    """Delete records with XX country code"""
    try:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM phone WHERE country_code='XX'")
        conn.commit()
        print(f"{cursor.rowcount} records with XX country code deleted.")
    except sqlite3.Error as e:
        print("Error deleting XX records:", e)

def drop_phone_table(conn):
    """Drop the phone table"""
    try:
        cursor = conn.cursor()
        cursor.execute("DROP TABLE IF EXISTS phone")
        conn.commit()
        print("Table 'phone' dropped.")
    except sqlite3.Error as e:
        print("Error dropping table:", e)

def main():
    conn = create_connection()
    if conn is None:
        return

    create_table(conn)

    # Insert sample data for testing
    try:
        cursor = conn.cursor()
        sample_data = [
            ('US', '123-456-7890', 'CELLULAR'),
            ('US', '234-567-8901', 'HOME'),
            ('CA', '345-678-9012', 'CELLULAR'),
            ('XX', '456-789-0123', 'WORK')
        ]
        cursor.executemany("INSERT INTO phone (country_code, number, type) VALUES (?, ?, ?)", sample_data)
        conn.commit()
        print("Sample data inserted.\n")
    except sqlite3.Error as e:
        print("Error inserting sample data:", e)

    select_us_numbers(conn)
    update_phone_types(conn)
    delete_xx_records(conn)
    drop_phone_table(conn)

    conn.close()
    print("Database connection closed.")

if __name__ == "__main__":
    main()