import os

csv_dir = "C:\\_lib\\data\\1.working\\AshleyMadison\\data\\new_download\\CreditCardTransactions"
output_file = "_combined_data.csv"

# Specify the malformed header row as a string (adjust based on your actual malformed row)
malformed_header = "ACCOUNT,ACCOUNT NAME,AMOUNT,AUTH CODE,AVS,BRAND,CARD ENDING,CVD,FIRST NAME,LAST NAME,MERCHANT TRANS. ID,OPTION CODE,DATE,TXN ID,CONF. NO.,ERROR CODE,AUTH TYPE,TYPE,TXT_CITY%2CTXT_COUNTRY%2CTXT_EMAIL%2CTXT_PHONE%2CTXT_STATE%2CTXT_ADDR1%2CTXT_ADDR2%2CZIP%2CCONSUMER_IP,"  # Adjust this to match the exact string

# Get a list of all CSV files
csv_files = [f for f in os.listdir(csv_dir) if f.endswith(".csv")]

# Initialize an empty list to store all lines
all_lines = []

# Loop through all the files and read them into all_lines
for file in csv_files:
    file_path = os.path.join(csv_dir, file)

    with open(file_path, 'r', encoding='utf-8') as f:
        # Read all lines from the file
        lines = f.readlines()

        # Append all lines to all_lines
        all_lines.extend(lines)

# Remove blank lines and lines containing the malformed header data
cleaned_lines = [line.strip() for line in all_lines if line.strip() and malformed_header not in line]

# Write the cleaned lines to the output file
with open(output_file, 'w', encoding='utf-8') as f:
    for line in cleaned_lines:
        f.write(line + "\n")

print(f"Combined CSV saved to {output_file}")
