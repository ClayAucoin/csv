import mysql.connector
import csv

# Connect to MySQL (XAMPP)
conn = mysql.connector.connect(
    host="localhost",
    user="sam",
    password="samgoodman",  # XAMPP default is no password
    database="mydatabase"
)
cursor = conn.cursor()

# Fetch table names
cursor.execute("SHOW TABLES;")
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
