"""
python3 '/mnt/c/_lib/data/_scripts_/py/_projects/csv/handle_dups/handle_dups.py' FL_combined.csv
"""

import sys
import pandas as pd
import os


def remove_duplicates(input_file, chunk_size=500000):
    try:
        # Define output filename dynamically
        base_name, ext = os.path.splitext(input_file)
        output_file = f"{base_name}_dups_removed{ext}"

        # Use a set to track unique rows
        seen_rows = set()
        first_chunk = True

        # Process the file in chunks
        for chunk in pd.read_csv(input_file, chunksize=chunk_size, dtype=str, low_memory=False):
            chunk_tuple = [tuple(row) for row in chunk.itertuples(index=False, name=None)]
            unique_chunk = [row for row in chunk_tuple if row not in seen_rows]

            # Add to seen rows
            seen_rows.update(unique_chunk)

            # Convert back to DataFrame
            df_unique = pd.DataFrame(unique_chunk, columns=chunk.columns)

            # Append to output file
            df_unique.to_csv(output_file, mode='w' if first_chunk else 'a', index=False, header=first_chunk)
            first_chunk = False

        print(f"Duplicates removed. Output saved to: {output_file}")
    except Exception as e:
        print(f"Error processing file: {e}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python3 handle_dups.py <filename.csv>")
    else:
        input_filename = sys.argv[1]
        remove_duplicates(input_filename)
