"""
python3 '/mnt/c/_lib/data/_scripts_/py/_projects/csv/cleanurl/clean_url_single-ORIG.py' --input_file group8.csv --output_file group8_url.csv_cleaned.csv --url_column 14
"""


import re
import csv
import logging
import argparse

# Set up error logging
logging.basicConfig(filename='error.log', level=logging.ERROR)

# Updated regex patterns
# prefix_pattern = r'^(https?:\/\/)?(www\d?\.)?'  # Handles "http", "www", "ww2", etc.
prefix_pattern = r'^(http(s)?:?\/?\/?(www\d?\.)?)'

# suffix_pattern = r'(\.[a-z]{2,})([^\s\/\?]*)?([\/\?\:].*)?$'

www_pattern = r'^(www\.)'
com_pattern = r'[^www]\.com([^$]+)'
net_pattern = r'[^www]\.net([^$]+)'
couk_pattern = r'[^www]\.co.uk([^$]+)'
co_pattern = r'[^www]\.co/([^$]+)'
info_pattern = r'[^www]\.info([^$]+)'
biz_pattern = r'[^www]\.biz([^$]+)'
edu_pattern = r'[^www]\.edu([^$]+)'
org_pattern = r'[^www]\.org([^$]+)'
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
        url = re.sub(www_pattern, '', url)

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
    parser.add_argument('--input_file', required=True, help="Path to the input CSV file")
    parser.add_argument('--output_file', required=True, help="Path to the output CSV file")
    parser.add_argument('--url_column', required=True, type=int, help="The column number (1-based) containing URLs to clean")

    args = parser.parse_args()

    # Call process_file with arguments provided by the user
    process_file(args.input_file, args.output_file, args.url_column)
