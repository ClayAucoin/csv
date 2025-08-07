import mysql.connector
import csv

# Database connection details
MYSQL_HOST = "localhost"
MYSQL_USER = "sam"
MYSQL_PASSWORD = "samgoodman"
MYSQL_DATABASE = "mydatabase"

# Output CSV file
OUTPUT_CSV_FILE = "join_am_am_member_first_LEFT.csv"

# SQL query to join 5 large tables
SQL_QUERY = """
SELECT *
FROM am_am_member a
	LEFT JOIN aminno_member m ON a.pnum = m.pnum
	LEFT JOIN aminno_member_email e ON a.pnum = e.pnum
	LEFT JOIN member_details d ON a.pnum = d.pnum
	LEFT JOIN member_login l ON a.pnum = l.pnum
"""

def fetch_and_write():
    """Fetches data in chunks and writes to CSV without overloading memory."""
    try:
        # ✅ Use utf8mb4 & buffer results to avoid "Unread result found"
        conn = mysql.connector.connect(
            host=MYSQL_HOST,
            user=MYSQL_USER,
            password=MYSQL_PASSWORD,
            database=MYSQL_DATABASE,
            charset="utf8mb4"  # ✅ Force UTF-8 Encoding
        )
        cursor = conn.cursor(buffered=True)

        # Execute SQL query
        cursor.execute(SQL_QUERY)

        # Fetch column names
        column_names = [i[0] for i in cursor.description]

        # Open CSV file for writing
        with open(OUTPUT_CSV_FILE, "w", newline="", encoding="utf-8") as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow(column_names)  # Write header row

            # Fetch and write rows in chunks
            while True:
                rows = cursor.fetchmany(1000)  # ✅ Fetch 1000 rows at a time
                if not rows:
                    break

                # ✅ Handle encoding errors row-by-row
                safe_rows = []
                for row in rows:
                    try:
                        safe_row = [str(col).encode("utf-8", errors="replace").decode("utf-8") for col in row]
                        safe_rows.append(safe_row)
                    except UnicodeDecodeError:
                        print("⚠ Skipping row due to encoding error:", row)

                writer.writerows(safe_rows)  # Write batch to CSV

        print(f"✅ Data successfully exported to {OUTPUT_CSV_FILE}")

    except mysql.connector.Error as e:
        print(f"❌ Error: {e}")

    finally:
        cursor.close()
        conn.close()

# Run the function
fetch_and_write()