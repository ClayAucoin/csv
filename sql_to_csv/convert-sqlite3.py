import sqlite3
import csv

# Connect to SQLite (or create a new database)
conn = sqlite3.connect("database.db")
cursor = conn.cursor()

# Read and execute the SQL file
with open("input.sql", "r") as sql_file:
    sql_script = sql_file.read()
cursor.executescript(sql_script)
conn.commit()

# Fetch table names
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = cursor.fetchall()

for table in tables:
    table_name = table[0]
    output_csv = f"{table_name}.csv"

    # Fetch all data from the table
    cursor.execute(f"SELECT * FROM {table_name}")
    rows = cursor.fetchall()

    # Get column names
    column_names = [desc[0] for desc in cursor.description]

    # Write to CSV file
    with open(output_csv, "w", newline="") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(column_names)  # Write headers
        writer.writerows(rows)  # Write data

    print(f"Exported {table_name} to {output_csv}")

# Close connection
conn.close()
