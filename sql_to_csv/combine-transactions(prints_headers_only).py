import os
import pandas as pd

# Define the directory containing the CSV files
csv_dir = "C:\\_lib\\data\\1.working\\AshleyMadison\\data\\new_download\\CreditCardTransactions"
output_file = "_combined_data.csv"

# Specify the malformed header row as a string (adjust based on your actual malformed row)
malformed_header = "ACCOUNT,ACCOUNT NAME,AMOUNT,AUTH CODE,AVS,BRAND,CARD ENDING,CVD,FIRST NAME,LAST NAME,MERCHANT TRANS. ID,OPTION CODE,DATE,TXN ID,CONF. NO.,ERROR CODE,AUTH TYPE,TYPE,TXT_CITY%2CTXT_COUNTRY%2CTXT_EMAIL%2CTXT_PHONE%2CTXT_STATE%2CTXT_ADDR1%2CTXT_ADDR2%2CZIP%2CCONSUMER_IP,"  # Adjust this to match the exact string

# Get a list of all CSV files
csv_files = [f for f in os.listdir(csv_dir) if f.endswith(".csv")]

combined_data = []

# Flag to indicate if the header is already set
header_set = False

for file in csv_files:
    file_path = os.path.join(csv_dir, file)

    # Open the file to inspect and process its lines
    with open(file_path, 'r', encoding='utf-8') as f:
        # Read all non-empty lines
        lines = [line.strip() for line in f if line.strip()]

    # Find the index of the malformed header row and skip it
    for i, line in enumerate(lines):
        if line == malformed_header:
            malformed_header_index = i
            break
    else:
        # If malformed header is not found, set to 0 (no skipping)
        malformed_header_index = 0

    try:
        # Read the CSV while skipping the malformed header and blank lines
        df = pd.read_csv(file_path, header=None, skiprows=malformed_header_index, on_bad_lines="skip", quoting=3)

        # If it's the first valid file, set the header for consistency
        if not header_set:
            final_columns = df.iloc[0]  # First row as column names
            df = df.drop(0).reset_index(drop=True)  # Remove the header row from the data
            df.columns = final_columns  # Set the correct column names
            header_set = True  # Ensure header is set only once
        else:
            # For subsequent files, just append data rows (no header row)
            df.columns = final_columns  # Ensure correct columns
            combined_data.append(df)

    except pd.errors.ParserError as e:
        print(f"Error reading {file_path}: {e}")

# Combine all data into one DataFrame, including the first file
combined_data.insert(0, df)  # Insert the first file with its header at the beginning

# Combine all data into one DataFrame
final_df = pd.concat(combined_data, ignore_index=True)

# Save the final combined data to a CSV (no headers will be printed)
final_df.to_csv(output_file, index=False, header=False)

print(f"Combined CSV saved to {output_file}")

# Combine all data into one DataFrame (first file already has the header)
combined_data.insert(0, df)  # Insert the first file with its header at the beginning

# Combine all data into one DataFrame
final_df = pd.concat(combined_data, ignore_index=True)

# Save the final combined data to a CSV
final_df.to_csv(output_file, index=False)

print(f"Combined CSV saved to {output_file}")