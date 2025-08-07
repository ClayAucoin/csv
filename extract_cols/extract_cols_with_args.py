"""
python3 '/mnt/c/_lib/data/_scripts_/py/_projects/csv/extract_cols/extract_cols_with_args.py' _FINAL FL_combined.csv
"""

import pandas as pd
import os
import argparse
import logging

# Set up error logging
logging.basicConfig(filename='extract_columns_error.log', level=logging.ERROR,
                    format='%(asctime)s - %(levelname)s - %(message)s')

# Hardcoded field names
REQUIRED_COLUMNS = [
    "VoterID", "NameLast", "NameSuffix", "NameFirst", "NameMiddle", "ResidenceAddressLine1", "ResidenceAddressLine2",
    "ResidenceCity", "ResidenceState", "ResidenceZipcode", "MailingAddressLine1", "MailingAddressLine2",
    "MailingAddressLine3", "MailingCity", "MailingState", "MailingZipcode", "MailingCountry", "Gender", "BirthDate",
    "DaytimeAreaCode", "DaytimePhoneNumber", "DaytimePhoneExtension", "Emailaddress"
]

def extract_columns(input_directory, output_file):
    """
    Extracts specified columns from multiple CSV files and combines them into a single output file.

    Args:
        input_directory (str): Directory containing input CSV files.
        output_file (str): Path for the combined output CSV file.
    """

    combined_data = pd.DataFrame()

    print("Read df")

    # Iterate through each file in the input directory
    for filename in os.listdir(input_directory):

        print("Checking:     ", filename)

        if filename.endswith('.csv'):
            file_path = os.path.join(input_directory, filename)

            print("Working on:   ", filename)

            try:
                # Use a generator to read large files in chunks
                chunk_iterator = pd.read_csv(file_path, dtype=str, chunksize=10000)

                for chunk in chunk_iterator:
                    # Select only the required columns that exist in the file
                    df_selected = chunk[[col for col in REQUIRED_COLUMNS if col in chunk.columns]]

                    # Append to the combined dataframe
                    combined_data = pd.concat([combined_data, df_selected], ignore_index=True)

            except Exception as e:
                logging.error(f"Error processing file {filename}: {e}")

            print("Complete:     ", filename)
            print("")

    # Ensure the output contains all required columns, filling missing ones with NaN
    combined_data = combined_data.reindex(columns=REQUIRED_COLUMNS)

    try:
        # Save the combined data to the output file
        combined_data.to_csv(output_file, index=False)
    except Exception as e:
        logging.error(f"Error saving output file {output_file}: {e}")

if __name__ == "__main__":
    # Set up argument parsing
    parser = argparse.ArgumentParser(description="Extract specified columns from multiple CSV files and combine them into one.")
    parser.add_argument('input_directory', help="Path to the directory containing input CSV files.")
    parser.add_argument('output_file', help="Path for the combined output CSV file.")

    args = parser.parse_args()

    # Run the column extraction process
    extract_columns(args.input_directory, args.output_file)

print("----------------------------------------")
print("COMBINE COMPLETED")