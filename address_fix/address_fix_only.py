"""
python3 '/mnt/c/_lib/data/_scripts_/py/_projects/csv/address_fix/address_fix.py' in.csv
"""

import pandas as pd
import re
import sys
import os

# Dictionary to expand street type abbreviations
street_types = {
    "RD": "ROAD", "ST": "STREET", "AVE": "AVENUE", "LN": "LANE", "CT": "COURT",
    "BLVD": "BOULEVARD", "CIR": "CIRCLE", "DR": "DRIVE", "HWY": "HIGHWAY", "PL": "PLACE",
    "PKWY": "PARKWAY", "TRL": "TRAIL", "TER": "TERRACE", "PSGE": "PASSAGE"
}

"""
street_types = {}

street_types = {
    "PP BOX": "PO BOX", "POBOXX": "PO BOX", "POBOX": "PO BOX", "PO.O BOX": "PO BOX",
    "PO.BOX": "PO BOX", "PO OX": "PO BOX", "PO OBX": "PO BOX", "PO BXO": "PO BOX", "PO BX BO": "PO BOX",
    "PO BX": "PO BOX", "PO BOX #": "PO BOX", "PO BOIX": "PO BOX", "PO BOC": "PO BOX",
    "PO BIOX ": "PO BOX", "PO BIOX": "PO BOX", "PO B OX": "PO BOX", "P.P. BOX": "PO BOX",
    "P.O.OX": "PO BOX", "P.O.BOX": "PO BOX", "P.O.. BO": "PO BOX", "P.O. OBO": "PO BOX", "P.O. BOX": "PO BOX",
    "P.O. BOC": "PO BOX", "P.O. BO": "PO BOX", "P.O. B": "PO BOX", "P.O. #": "PO BOX", "P.O.": "PO BOX",
    "P.O, BOX": "PO BOX", "P.O BOX": "PO BOX", "P.O . BO": "PO BOX", "P.O": "PO BOX", "P. O. BO": "PO BOX",
    "P. O.": "PO BOX", "P. O BOX": "PO BOX", "P,O. BOX": "PO BOX", "P,O, BOX": "PO BOX", "P P OBX": "PO BOX",
    "P OBOX": "PO BOX", "P O BOX#": "PO BOX ", "P O BOX": "PO BOX", "P O BIX": "PO BOX", "P O B OX": "PO BOX",
    "P O #": "PO BOX ", "P O": "PO BOX", "P BOX": "PO BOX", "P 0 BOX": "PO BOX", "P  O BOX": "PO BOX",
    "PO BO": "PO BOX", "POB": "PO BOX", "PO": "PO BOX"
}
"""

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


import re
import pandas as pd


# Function to normalize variations of "PO BOX"
def normalize_po_box(address):
    if pd.isna(address):
        return address  # Return as is if missing

    # Convert to uppercase for uniformity
    address = address.upper()

    # Handle multiple ways "PO BOX" can appear, including typos and spaces
    address = re.sub(
        r'\bP[., ]?[Oo0]?[., ]?(?:B[0O][X]|BX|B0X|BOC|BOIX|B OX|OBOX|BIOX|BXO|OBX)\b',
        'PO BOX',
        address
    )

    # Fix misplaced spaces (e.g., "P O BOX" → "PO BOX")
    address = re.sub(r'\bP\s+O\s+BOX\b', 'PO BOX', address)

    # Handle redundant or misplaced "BOX" (e.g., "PO BX BOX" → "PO BOX")
    address = re.sub(r'\b(PO BOX)\s+BOX\b', r'\1', address)

    # Remove trailing periods, commas, or extra spaces around "PO BOX"
    address = re.sub(r'\bPO BOX[., ]*\b', 'PO BOX', address)

    # Final cleanup of excessive spaces
    address = re.sub(r'\s+', ' ', address).strip()

    return address


# Function to split Address2 into city, state, and zip
def split_address2(address2):
    if pd.isna(address2):
        return "", "", ""  # Return empty values if missing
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
output_file = f"{os.path.splitext(input_file)[0]}_address_fix.csv"

# Read input CSV
df = pd.read_csv(input_file, dtype=str)

# Process Address1 and MailingAddress1
df["NEW_Address1"] = df["RESIDENTIAL_ADDRESS1"].apply(lambda x: expand_address(x))
df["NEW_MailingAddress1"] = df["MAILING_ADDRESS1"].apply(lambda x: expand_address(x))

# df["NEW_Address1"] = df["Address1"].apply(lambda x: normalize_po_box(expand_address(x)))
# df["NEW_MailingAddress1"] = df["MAILING_ADDRESS1"].apply(lambda x: normalize_po_box(expand_address(x)))

# df["NEW_MAILING_ADDRESS1"] = df["MAILING_ADDRESS1"].apply(lambda x: normalize_po_box(x))

# Process Address2 and MailingAddress2
# df[["NEW_CITY", "NEW_ST", "NEW_ZIP"]] = df["Address2"].apply(lambda x: pd.Series(normalize_po_box(split_address2(x))))
# df[["NEW_MailingCITY", "NEW_MailingST", "NEW_MailingZIP"]] = df["Mailing CityStateZip"].apply(lambda x: pd.Series(normalize_po_box(split_address2(x))))

# Save output
df.to_csv(output_file, index=False)

print("Processing complete. Output saved to", output_file)
