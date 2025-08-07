"""
python3 '/mnt/c/_lib/data/_scripts_/py/_projects/csv/sort/sort_file.py' OH_combined.csv SOS_VOTERID
"""

import csv
import sys
import heapq
import os

def sort_csv(input_file, sort_fields=None, chunk_size=100000):
    # Function to read a chunk of rows from the CSV file
    def read_chunk(input_file, start, chunk_size):
        with open(input_file, mode='r', newline='', encoding='utf-8') as infile:
            reader = csv.reader(infile)
            header = next(reader)  # Read header
            rows = []
            for i, row in enumerate(reader, 1):
                if start < i <= start + chunk_size:
                    rows.append(row)
            return header, rows

    # Function to sort a chunk and write it to a temporary file
    def sort_and_write_chunk(chunk, temp_file_index, header, sort_fields):
        chunk.sort(key=lambda row: tuple(row[field] for field in sort_fields))
        temp_file_name = f"chunk_{temp_file_index}.csv"
        with open(temp_file_name, mode='w', newline='', encoding='utf-8') as temp_file:
            writer = csv.writer(temp_file)
            writer.writerow(header)  # Write header
            writer.writerows(chunk)  # Write sorted rows
        return temp_file_name

    # Open input file to read and process data in chunks
    temp_files = []
    chunk_start = 0
    temp_file_index = 0

    # Open input file once to determine header and field indices for sorting
    with open(input_file, mode='r', newline='', encoding='utf-8') as infile:
        reader = csv.reader(infile)
        header = next(reader)  # Read header
        if sort_fields is None:
            sort_fields = range(len(header))  # Sort by all fields
        else:
            # Convert field names to column indices
            sort_fields = [header.index(field.strip()) for field in sort_fields]

        # Process the file in chunks
        while True:
            header, rows = read_chunk(input_file, chunk_start, chunk_size)
            if not rows:
                break  # No more rows to process
            temp_file_name = sort_and_write_chunk(rows, temp_file_index, header, sort_fields)
            temp_files.append(temp_file_name)
            chunk_start += chunk_size
            temp_file_index += 1

    # Merge all sorted chunks into the final output file
    output_file = input_file.replace('.csv', '_sorted.csv')
    with open(output_file, mode='w', newline='', encoding='utf-8') as outfile:
        writer = csv.writer(outfile)
        writer.writerow(header)  # Write header

        # Open all temp files for reading
        temp_files_open = [open(temp_file, mode='r', newline='', encoding='utf-8') for temp_file in temp_files]
        readers = [csv.reader(temp_file) for temp_file in temp_files_open]

        # Skip header in each temp file
        for reader in readers:
            next(reader)

        # Merge sorted rows from each chunk using heapq.merge
        merged_rows = heapq.merge(*readers, key=lambda row: tuple(row[field] for field in sort_fields))

        # Write the merged rows to the output file
        writer.writerows(merged_rows)

    # Clean up temporary chunk files after processing
    for temp_file in temp_files:
        os.remove(temp_file)

    print(f"File sorted and saved as {output_file}")

if __name__ == "__main__":
    # Get input file and sorting fields from command-line arguments
    if len(sys.argv) < 2:
        print("Usage: python3 sort_file.py <input_file> [field1 field2 ...]")
        sys.exit(1)

    input_file = sys.argv[1]
    sort_fields = sys.argv[2:] if len(sys.argv) > 2 else None

    sort_csv(input_file, sort_fields)
