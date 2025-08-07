"""
python3 '/mnt/c/_lib/data/_scripts_/py/_projects/csv/cleanurl/clean_url_dir.py' data 9
OR
python3 '/mnt/c/_lib/data/_scripts_/py/_projects/csv/cleanurl/clean_url_dir.py' data "URL_FIELD"
"""


import re
import csv
import logging
import argparse
import os
import glob

# Set up error logging
logging.basicConfig(filename='error.log', level=logging.ERROR)

# Regex patterns for URL cleanup
prefix_pattern = r'^(http(s)?:?\/?\/?(www\d?\.)?)'
suffix_patterns = {
    '.com': r'\.com([^$]+)',
    '.net': r'\.net([^$]+)',
    '.co.uk': r'\.co.uk([^$]+)',
    '.co': r'\.co/([^$]+)',
    '.info': r'\.info([^$]+)',
    '.biz': r'\.biz([^$]+)',
    '.edu': r'\.edu([^$]+)',
    '.org': r'\.org([^$]+)',
}
hack_question_pattern = r'/|\?'

def clean_url(url):
    """Cleans the URL by removing prefixes and normalizing suffixes."""
    try:
        url = url.lower()  # Convert to lowercase

        # Normalize suffixes
        for ext, pattern in suffix_patterns.items():
            url = re.sub(pattern, ext, url)
        url = re.sub(hack_question_pattern, '', url)

        # Remove common prefixes
        url = re.sub(prefix_pattern, '', url)
        if url.startswith('www.'):
            url = url.replace('www.', '')
        if url.startswith('ww2.'):
            url = url.replace('ww2.', '')

    except Exception as e:
        logging.error(f"Error cleaning URL: {url}, Error: {e}")
        return url  # Return the original URL in case of an error

    return url

def process_file(input_file, output_file, url_column):
    """Process large CSV files line-by-line and write cleaned data to output."""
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

if __name__ == "__main__":
    # Set up argument parsing
    parser = argparse.ArgumentParser(description="Clean URLs in a directory of CSV files, optimized for large files.")
    parser.add_argument('input_dir', help="Path to the input directory containing CSV files")
    parser.add_argument('url_column', help="Column number (1-based) or column name containing URLs")

    args = parser.parse_args()

    # Convert column index from 1-based to 0-based if given as a number
    url_column = int(args.url_column) - 1 if args.url_column.isdigit() else args.url_column

    # Ensure 'cleaned' output directory exists
    output_dir = "cleaned"
    os.makedirs(output_dir, exist_ok=True)

    # Get all CSV files in the input directory
    input_files = glob.glob(os.path.join(args.input_dir, '*.csv'))

    # Process each file in the directory
    for input_file in input_files:
        output_file = os.path.join(output_dir, os.path.basename(input_file))
        process_file(input_file, output_file, url_column)
