"""
python3 '/mnt/c/_lib/data/_scripts_/py/_projects/csv/handle_dups/output_dups.py' FL_combined_dups_removed.csv VoterID
"""

import csv
import sys
from collections import Counter


def find_duplicates(input_filename, field_name):
    output_filename = f"{input_filename.rsplit('.', 1)[0]}_dups.csv"

    # First pass: Count occurrences of each value in the specified field
    with open(input_filename, newline='', encoding='utf-8') as infile:
        reader = csv.reader(infile)
        header = next(reader)

        if field_name not in header:
            print(f"Error: Field '{field_name}' not found in the CSV file.")
            sys.exit(1)

        field_index = header.index(field_name)
        value_counts = Counter(row[field_index] for row in reader)

    # Find values that appear more than once
    duplicate_values = {key for key, count in value_counts.items() if count > 1}

    if not duplicate_values:
        print("No duplicates found.")
        return

    # Second pass: Write only duplicate rows to the output file
    with open(input_filename, newline='', encoding='utf-8') as infile, \
            open(output_filename, 'w', newline='', encoding='utf-8') as outfile:

        reader = csv.reader(infile)
        writer = csv.writer(outfile)

        writer.writerow(header)  # Write the header row

        next(reader)  # Skip header again
        for row in reader:
            if row[field_index] in duplicate_values:
                writer.writerow(row)

    print(f"Duplicate rows written to {output_filename}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python output_dups.py <filename.csv> <field>")
        sys.exit(1)

    input_filename = sys.argv[1]
    field_name = sys.argv[2]
    find_duplicates(input_filename, field_name)
