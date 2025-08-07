"""
python3 '/mnt/c/_lib/data/_scripts_/py/_projects/csv/cleanurl/clean_url_dir-ORIG.py' --input_dir data --output_dir cleaned --url_column 9
"""

import re
import csv
import logging
import argparse
import os
import glob

# Set up error logging
logging.basicConfig(filename='error.log', level=logging.ERROR)

# Updated regex patterns
# prefix_pattern = r'^(https?:\/\/)?(www\d?\.)?'  # Handles "http", "www", "ww2", etc.
prefix_pattern = r'^(http(s)?:?\/?\/?(www\d?\.)?)'

# suffix_pattern = r'(\.[a-z]{2,})([^\s\/\?]*)?([\/\?\:].*)?$'
# suffix_pattern = r'(\.[a-z]{2,})([^\s\/\?]*)?([\/\?\:].*)?$'

www_pattern = r'^(www\.)'
com_pattern = r'\.com([^$]+)'
net_pattern = r'\.net([^$]+)'
couk_pattern = r'\.co.uk([^$]+)'
co_pattern = r'\.co/([^$]+)'
info_pattern = r'\.info([^$]+)'
biz_pattern = r'\.biz([^$]+)'
edu_pattern = r'\.edu([^$]+)'
org_pattern = r'\.org([^$]+)'
hack_question_pattern = r'/|\?'

def clean_url(url):
    """Clean the URL by removing prefixes and normalizing suffixes."""
    try:
        # Convert to lowercase for consistency
        url = url.lower()

        # Normalize the suffix, ensuring valid subdomains/extensions remain
        # url = re.sub(suffix_pattern, r'\1', url)

        # Handle extension or other suffix cases
        url = re.sub(com_pattern, '.com', url)
        url = re.sub(net_pattern, '.net', url)
        url = re.sub(couk_pattern, '.co.uk', url)
        url = re.sub(co_pattern, '.co', url)
        url = re.sub(info_pattern, '.info', url)
        url = re.sub(biz_pattern, '.biz', url)
        url = re.sub(edu_pattern, '.edu', url)
        url = re.sub(org_pattern, '.org', url)
        url = re.sub(hack_question_pattern, '', url)
        url = re.sub(info_pattern, '.info', url)

        # Handle 'https://www.' or other prefix cases
        url = re.sub(prefix_pattern, '', url)

        # Handle 'www.' or other prefix cases
        # url = re.sub(www_pattern, '', url)
        if url.startswith('www.'):
            url = url.replace('www.', '')

        # Special handling for edge cases
        if url.startswith('ww2.'):
            url = url.replace('ww2.', '')

    except Exception as e:
        # Log any unexpected errors during regex processing
        logging.error(f"Error cleaning URL: {url}, Error: {e}")
        return url  # Return the original URL in case of an error

    return url

def process_file(input_file, output_file, url_column):
    """Process the input CSV file and write cleaned URLs to the output file."""
    with open(input_file, newline='', encoding='utf-8') as infile, open(output_file, mode='w', newline='', encoding='utf-8') as outfile:
        reader = csv.reader(infile)
        writer = csv.writer(outfile)

        # Read and process the header if exists
        header = next(reader, None)
        if header:
            writer.writerow(header)

        # Process each row and clean URLs
        for row in reader:
            try:
                # Extract URL from the specified column (0-based index)
                url = row[url_column - 1]
                # Clean the URL and update the row
                row[url_column - 1] = clean_url(url)
            except IndexError:
                logging.error(f"Row with missing column index {url_column} skipped: {row}")
                continue  # Skip rows with insufficient columns
            writer.writerow(row)

# Set up argument parsing
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Clean URLs in a CSV file")
    parser.add_argument('--input_dir', required=True, help="Path to the input directory containing CSV files")
    parser.add_argument('--output_dir', required=True, help="Path to the output directory where cleaned files will be saved")
    parser.add_argument('--url_column', required=True, type=int, help="The column number (1-based) containing URLs to clean")

    args = parser.parse_args()

    # Get all CSV files in the input directory
    input_files = glob.glob(os.path.join(args.input_dir, '*.csv'))

    # Process each file in the directory
    for input_file in input_files:
        # Construct output file path
        output_file = os.path.join(args.output_dir, os.path.basename(input_file))

        # Call process_file for each CSV file
        process_file(input_file, output_file, args.url_column)
