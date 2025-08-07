"""
python3 '/mnt/c/_lib/data/_scripts_/py/_projects/csv/address_fix/address_fix_and_fill.py' OH_combined.csv
"""

import pandas as pd
import re
import sys
import os

# Dictionary to expand street type abbreviations
"""
street_types = {}
"""
street_types = {
    "RD": "ROAD", "ST": "STREET", "AVE": "AVENUE", "LN": "LANE", "CT": "COURT",
    "BLVD": "BOULEVARD", "CIR": "CIRCLE", "DR": "DRIVE", "HWY": "HIGHWAY", "PL": "PLACE",
    "PKWY": "PARKWAY", "TRL": "TRAIL", "TER": "TERRACE", "PSGE": "PASSAGE"
}

# Function to expand abbreviations in address fields
def expand_address(address):
    if pd.isna(address):
        return address  # Return as is if missing
    words = address.upper().split()  # Convert to uppercase for consistency
    for i in range(len(words)):
        if words[i] in street_types:
            # Ensure it's not part of another word by checking surrounding spaces
            if re.fullmatch(r"[A-Z]+", words[i]):
                words[i] = street_types[words[i]]
    return " ".join(words)


# Function to normalize variations of "PO BOX"
def normalize_po_box(address):
    if pd.isna(address):
        return address  # Return as is if missing

    # Regular expression to match common "PO BOX" variations
    address = re.sub(r'\b[Pp][., ]?[Oo][., ]?(?:[Bb][., ]?[Oo][., ]?[Xx]|\d+)', 'PO BOX', address, flags=re.IGNORECASE)

    return address.strip()


# Function to split Address2 into city, state, and zip
def split_address2(address2):
    if pd.isna(address2):
        return "", "", ""  # Return empty values if missing
    match = re.match(r"(.+?)\s([A-Z]{2})\s(\d{5}(?:-\d{4})?)$", address2)
    if match:
        city, state, zip_code = match.groups()
        return city, state, zip_code
    return address2, "", ""  # Return original if pattern not matched


# Function to parse "Alternate Address Name"
def parse_alternate_address(alt_address):
    if pd.isna(alt_address):
        return "", "", "", ""
    parts = [p.strip() for p in alt_address.split(",")]
    if len(parts) < 3:
        return "", "", "", ""  # Ensure we have enough parts

    address = parts[0]
    city = parts[1].replace(",", "").strip()  # Remove any comma and strip spaces
    state_zip = parts[2].split()

    if len(state_zip) < 2:
        return expand_address(address), city.upper(), "", ""

    state = state_zip[0].upper()
    zip_code = state_zip[1]

    # return expand_address(address), city.upper(), state, zip_code
    return normalize_po_box(expand_address(address)), city.upper(), state, zip_code


# Get input file from command line
if len(sys.argv) != 2:
    print("Usage: python script.py <input_file.csv>")
    sys.exit(1)

input_file = sys.argv[1]
output_file = f"{os.path.splitext(input_file)[0]}_output.csv"

# Read input CSV
df = pd.read_csv(input_file, dtype=str)

# Process Address1 and MailingAddress1
df["NEW_Address1"] = df["Address1"].apply(lambda x: normalize_po_box(expand_address(x)))
df["NEW_MailingAddress1"] = df["Mailing Address1"].apply(lambda x: normalize_po_box(expand_address(x)))

# Process Address2 and MailingAddress2
df[["NEW_CITY", "NEW_ST", "NEW_ZIP"]] = df["Address2"].apply(lambda x: pd.Series(split_address2(x)))
df[["NEW_MailingCITY", "NEW_MailingST", "NEW_MailingZIP"]] = df["Mailing CityStateZip"].apply(lambda x: pd.Series(split_address2(x)))

# Process Absentee Address Name
df[["Alt_Address1", "Alt_City", "Alt_St", "Alt_Zip"]] = df["Absentee Address Name"].apply(lambda x: pd.Series(parse_alternate_address(x)))

# Fill in missing NEW_Mailing* fields if Absentee Address Name is different
def fill_mailing(row):
    if row["NEW_MailingAddress1"] == "" and row["Alt_Address1"] != row["NEW_Address1"]:
        row["NEW_MailingAddress1"] = row["Alt_Address1"]
    if row["NEW_MailingCITY"] == "" and row["Alt_City"] != row["NEW_CITY"]:
        row["NEW_MailingCITY"] = row["Alt_City"]
    if row["NEW_MailingST"] == "" and row["Alt_St"] != row["NEW_ST"]:
        row["NEW_MailingST"] = row["Alt_St"]
    if row["NEW_MailingZIP"] == "" and row["Alt_Zip"] != row["NEW_ZIP"]:
        row["NEW_MailingZIP"] = row["Alt_Zip"]
    return row

df = df.apply(fill_mailing, axis=1)

# Save output
df.to_csv(output_file, index=False)

print("Processing complete. Output saved to", output_file)
