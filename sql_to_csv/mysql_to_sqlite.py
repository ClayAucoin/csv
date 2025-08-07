import re

def convert_mysql_to_sqlite(mysql_file, sqlite_file):
    with open(mysql_file, 'r', encoding='latin-1', errors='replace') as f:
        sql = f.read()

    # Fix AUTOINCREMENT syntax
    sql = re.sub(r"\bint\(\d+\) NOT NULL AUTO_INCREMENT\b", "INTEGER PRIMARY KEY AUTOINCREMENT", sql)
    sql = re.sub(r"\bAUTO_INCREMENT\b", "AUTOINCREMENT", sql)

    # Remove MySQL-specific statements
    sql = re.sub(r"LOCK TABLES .*?;", "", sql, flags=re.DOTALL)
    sql = re.sub(r"UNLOCK TABLES;", "", sql)
    sql = re.sub(r"ENGINE=.*?;", ";", sql)  # Remove MySQL engine types

    # Fix backslash escape sequences
    sql = sql.replace("\\'", "''")  # Convert MySQL-style escaping to SQLite format
    sql = sql.replace('\\"', '"')   # Remove unnecessary escaping

    # Fix potential issues with '1)' syntax
    sql = re.sub(r"'\d+\)", lambda m: m.group(0).replace("'", ""), sql)  # Remove extra single quotes from numbers

    with open(sqlite_file, 'w', encoding='utf-8') as f:
        f.write(sql)

    print(f"Converted SQL saved to {sqlite_file}")

# Run conversion
convert_mysql_to_sqlite("C:\\_lib\\data\\1.working\\AshleyMadison\\data\\new_download\\_all_dumps\\am_am.sql",
                        "C:\\_lib\\data\\1.working\\AshleyMadison\\data\\new_download\\_all_dumps\\am_am.sqlite.sql")
