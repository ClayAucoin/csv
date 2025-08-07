"""
python3 '/mnt/c/_lib/data/_scripts_/py/_projects/csv/validate_date/validate_date.py' --input_file whitepages.csv --date_col 5
"""

import argparse
import csv
import os
from datetime import datetime

def is_valid_date(date_str, date_format="%Y-%m-%d"):
    """Check if the given date string is a valid date."""
    try:
        datetime.strptime(date_str, date_format)
        return True
    except ValueError:
        return False

def process_csv(input_file, date_col):
    """Process the CSV file and separate valid and invalid date rows."""
    base_name, ext = os.path.splitext(input_file)
    valid_file = f"{base_name}_valid_date{ext}"
    invalid_file = f"{base_name}_invalid_date{ext}"
    
    with open(input_file, newline='', encoding='utf-8') as csvfile:
        reader = csv.reader(csvfile)
        header = next(reader)  # Read the header
        
        with open(valid_file, 'w', newline='', encoding='utf-8') as valid_csv, \
            open(invalid_file, 'w', newline='', encoding='utf-8') as invalid_csv:
            
            valid_writer = csv.writer(valid_csv)
            invalid_writer = csv.writer(invalid_csv)
            
            valid_writer.writerow(header)
            invalid_writer.writerow(header)
            
            for row in reader:
                if len(row) > date_col and is_valid_date(row[date_col]):
                    valid_writer.writerow(row)
                else:
                    invalid_writer.writerow(row)
    
    print(f"Processing complete. Files saved as:\n{valid_file}\n{invalid_file}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Validate date column in CSV and separate valid/invalid rows.")
    parser.add_argument("--input_file", required=True, help="Path to the input CSV file")
    parser.add_argument("--date_col", type=int, required=True, help="Index of the date column (0-based index)")
    
    args = parser.parse_args()
    process_csv(args.input_file, args.date_col)
