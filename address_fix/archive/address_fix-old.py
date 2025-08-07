import pandas as pd
import re
import sys
import os

# Dictionary to expand street type abbreviations
street_types = {
    "RD": "ROAD", "ST": "STREET", "AVE": "AVENUE", "LN": "LANE", "CT": "COURT",
    "BLVD": "BOULEVARD", "CIR": "CIRCLE", "DR": "DRIVE", "HWY": "HIGHWAY", "PL": "PLACE",
    "PKWY": "PARKWAY", "TRL": "TRAIL", "TER": "TERRACE", "PSGE": "PASSAGE", "STE": "SUITE"
}

# Function to expand abbreviations in Address1
def expand_address(address):
    words = address.split()
    for i in range(len(words)):
        if words[i] in street_types:
            # Ensure it's not part of another word and not followed by a unit identifier
            if (i == len(words) - 1 or words[i + 1] not in {"APT", "UNIT", "LOT"}) and not re.search(r"[a-zA-Z]", words[i - 1] if i > 0 else ""):
                words[i] = street_types[words[i]]
    return " ".join(words)

# Function to split Address2 into city, state, and zip
def split_address2(address2):
    match = re.match(r"(.+?)\s([A-Z]{2})\s(\d{5}(?:-\d{4})?)$", address2)
    if match:
        city, state, zip_code = match.groups()
        return city, state, zip_code
    return address2, "", ""  # Return original if pattern not matched

# Get input file from command line
if len(sys.argv) != 2:
    print("Usage: python script.py <input_file.csv>")
    sys.exit(1)

input_file = sys.argv[1]
output_file = f"{os.path.splitext(input_file)[0]}_output.csv"

# Read input CSV
df = pd.read_csv(input_file, dtype=str)

# Process Address1
df["NEW_Address1"] = df["Address1"].apply(expand_address)

# Process Address2
df[["NEW_CITY", "NEW_ST", "NEW_ZIP"]] = df["Address2"].apply(lambda x: pd.Series(split_address2(x)))

# Save output
df.to_csv(output_file, index=False)

print("Processing complete. Output saved to", output_file)
