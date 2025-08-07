"""
python3 '/mnt/c/_lib/data/_scripts_/py/_projects/csv/extract_cols/extract_cols_with_timer.py' data usaConsumer2021.csv
"""

import pandas as pd
import os
import time
import sys
from threading import Thread, Event

def print_timer(label, start_time, stop_event):
    """Prints a live updating timer in the terminal."""
    while not stop_event.is_set():
        elapsed_time = time.time() - start_time
        sys.stdout.write(f"\r{label} {int(elapsed_time // 60):02}:{int(elapsed_time % 60):02}   ")
        sys.stdout.flush()
        time.sleep(1)
    sys.stdout.write("\n")  # Ensure a new line after stopping the timer.


def extract_columns(input_directory, output_file, required_columns):
    """
    Extracts specified columns from multiple CSV files and appends them into a single output file.

    Args:
        input_directory (str): Directory containing input CSV files.
        output_file (str): Path for the combined output CSV file.
        required_columns (list): List of column names to extract.
    """
    start_time_total = time.time()

    # Create the output file and write headers only once
    with open(output_file, 'w') as f:
        f.write(','.join(required_columns) + '\n')

    print(f"\nProcessing started...")

    # Iterate through each file in the input directory
    for filename in os.listdir(input_directory):
        if filename.endswith('.csv'):
            file_path = os.path.join(input_directory, filename)

            print(f"\nFile:    {filename}")

            start_time_file = time.time()
            stop_event = Event()

            # Start the live timer
            timer_thread = Thread(target=print_timer, args=("Time:   ", start_time_file, stop_event),
                                  daemon=True)
            timer_thread.start()

            try:
                # Read the CSV file, forcing all columns to be strings
                df = pd.read_csv(file_path, dtype=str)

                # Select only the required columns that exist in the file
                df_selected = df[[col for col in required_columns if col in df.columns]]

                # Append to the output file immediately
                df_selected.to_csv(output_file, mode='a', header=False, index=False)

            except Exception as e:
                print(f"\nError processing file {filename}: {e}")

            # Stop the timer
            stop_event.set()
            timer_thread.join()

            elapsed_time_file = time.time() - start_time_file
            print(f"Done in: {int(elapsed_time_file // 60):02}:{int(elapsed_time_file % 60):02}")

    # Final total processing time
    total_elapsed_time = time.time() - start_time_total
    print(f"\nCombine completed in {int(total_elapsed_time // 60):02}:{int(total_elapsed_time % 60):02}\n")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python extract_cols_with_timer.py <input_directory> <output_file>")
        sys.exit(1)

    input_directory = sys.argv[1]
    output_file = sys.argv[2]

    # Define required columns here
    required_columns = [
        "AddressID","IndividualId","personfirstname","personmiddleinitial","personlastname","PersonSurnameSuffix","persontitleofrespect","primaryaddress","secondaryaddress","state","ZipCode","Zip_4","cityname","FullPhoneNumber","IsMobile","persongender","persondateofbirthyear","persondateofbirthmonth","persondateofbirthday","email","datasource","ip","dttm"
    ]

    extract_columns(input_directory, output_file, required_columns)
