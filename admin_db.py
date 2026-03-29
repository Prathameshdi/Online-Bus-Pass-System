import sqlite3
import time

# Define the database name for admin users (change to your actual database name)
DB_ADMIN_NAME = 'admin.db'

# Retry mechanism for locked database
def get_admin_users():
    max_retries = 5
    for attempt in range(max_retries):
        try:
            # Connect to the admin database with a timeout to prevent the 'database is locked' error
            conn = sqlite3.connect(DB_ADMIN_NAME, timeout=10)
            cursor = conn.cursor()

            # Execute a SQL query to retrieve data from the 'admin_users' table
            cursor.execute("SELECT * FROM admin_users")

            # Fetch all the rows from the result set
            rows = cursor.fetchall()

            # Print the data
            for row in rows:
                print(row)

            break  # Success, exit the loop
        except sqlite3.OperationalError as e:
            if "database is locked" in str(e):
                print(f"Database is locked, retrying... ({attempt + 1}/{max_retries})")
                time.sleep(1)  # Wait for a while before retrying
            else:
                raise e  # If it's another error, raise it
        finally:
            # Close the database connection
            conn.close()

# Call the function to fetch and print admin users
get_admin_users()
