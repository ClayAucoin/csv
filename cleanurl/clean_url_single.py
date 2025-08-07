"""
python3 '/mnt/c/_lib/data/_scripts_/py/_projects/csv/cleanurl/clean_url_single.py' group8.csv 14
OR
python3 '/mnt/c/_lib/data/_scripts_/py/_projects/csv/cleanurl/clean_url_single.py' group8.csv "URL_FIELD"
"""


import re
import csv
import logging
import argparse
import os

# Set up error logging
logging.basicConfig(filename='error.log', level=logging.ERROR)

# Updated regex patterns
prefix_pattern = r'^(http(s)?:?\/?\/?(www\d?\.)?)'
www_pattern = r'^(www\.)'
suffix_patterns = {
    '.com': r'[^www]\.com([^$]+)',
    '.net': r'[^www]\.net([^$]+)',
    '.co.uk': r'[^www]\.co.uk([^$]+)',
    '.co': r'[^www]\.co/([^$]+)',
    '.info': r'[^www]\.info([^$]+)',
    '.biz': r'[^www]\.biz([^$]+)',
    '.edu': r'[^www]\.edu([^$]+)',
    '.org': r'[^www]\.org([^$]+)',
}
hack_question_pattern = r'/|\?'

def clean_url(url):
    """Clean the URL by removing prefixes and normalizing suffixes."""
    try:
        url = url.lower()  # Convert to lowercase

        # Normalize suffixes
        for ext, pattern in suffix_patterns.items():
            url = re.sub(pattern, ext, url)
        url = re.sub(hack_question_pattern, '', url)

        # Remove common prefixes
        url = re.sub(prefix_pattern, '', url)
        url = re.sub(www_pattern, '', url)

        # Special handling for edge cases
        if url.startswith('ww2.'):
            url = url.replace('ww2.', '')

    except Exception as e:
        logging.error(f"Error cleaning URL: {url}, Error: {e}")
        return url  # Return the original URL in case of an error

    return url

def process_file(input_file, url_column):
    """Process the input CSV file and write cleaned URLs to the output file."""
    output_file = os.path.splitext(input_file)[0] + "_url_cleaned.csv"  # Add suffix to filename

    with open(input_file, newline='', encoding='utf-8') as infile, open(output_file, mode='w', newline='', encoding='utf-8', buffering=1) as outfile:
        reader = csv.reader(infile)
        writer = csv.writer(outfile)

        # Read and process the header
        header = next(reader, None)
        if header:
            writer.writerow(header)

            # If column is given as a name, get the index
            if isinstance(url_column, str):
                try:
                    url_column = header.index(url_column)  # Convert column name to index
                except ValueError:
                    logging.error(f"Column '{url_column}' not found in {input_file}")
                    return

        # Process each row without storing everything in memory
        for row in reader:
            try:
                if len(row) > url_column:
                    row[url_column] = clean_url(row[url_column])  # Clean the URL
                writer.writerow(row)
            except IndexError:
                logging.error(f"Row with missing column index {url_column} skipped: {row}")
                continue  # Skip rows with insufficient columns
            except csv.Error as e:
                logging.error(f"CSV Error: {e} in row: {row}")
                continue  # Skip corrupt rows

    print(f"Processed file saved as: {output_file}")

if __name__ == "__main__":
    # Set up argument parsing
    parser = argparse.ArgumentParser(description="Clean URLs in a CSV file, optimized for large files.")
    parser.add_argument('input_file', help="Path to the input CSV file")
    parser.add_argument('url_column', help="Column number (1-based) or column name containing URLs")

    args = parser.parse_args()

    # Convert column index from 1-based to 0-based if given as a number
    url_column = int(args.url_column) - 1 if args.url_column.isdigit() else args.url_column

    # Process the file
    process_file(args.input_file, url_column)
