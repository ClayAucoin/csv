"""
python3 '/mnt/c/_lib/data/_scripts_/py/_projects/csv/log_files/normalize_delimiter.py' xaa.txt
"""


import re
import sys


# Function to detect the delimiter in a line
def detect_delimiter(line):
    possible_delimiters = ['\t', '|', ', ', ',', ':', ';']
    # Check for which delimiter appears the most
    delimiter_counts = {delimiter: line.count(delimiter) for delimiter in possible_delimiters}
    # Return the most frequent delimiter
    return max(delimiter_counts, key=delimiter_counts.get, default=None)


# Function to process each line and split it correctly
def process_line(line):
    # Detect delimiter
    delimiter = detect_delimiter(line)

    # If the line contains URLs with colons, we need to handle it carefully.
    # Regex pattern to find URL-like patterns that include http://, https://, android://
    url_pattern = r'http[s]?://[^\s]+|android://[^\s]+'
    urls = re.findall(url_pattern, line)

    # Replace URLs temporarily with placeholders to avoid splitting them
    for idx, url in enumerate(urls):
        line = line.replace(url, f"{{URL{idx}}}")

    # Now split by the detected delimiter
    if delimiter:
        parts = line.split(delimiter)
    else:
        # If no delimiter detected, return the line as is
        parts = [line]

    # Restore URLs by replacing placeholders back with the actual URLs
    for idx, url in enumerate(urls):
        parts = [part.replace(f"{{URL{idx}}}", url) for part in parts]

    # Join the parts into CSV format (comma-delimited)
    return ','.join(parts)


def process_file(input_file):
    output_filename = f"{input_file}_processed.csv"

    try:
        with open(input_file, 'r', encoding='utf-8', errors='ignore') as f, open(output_filename, 'w') as output_file:
            for line in f:
                line = line.strip()
                processed_line = process_line(line)
                output_file.write(processed_line + '\n')

        print(f"File processed successfully: {output_filename}")

    except Exception as e:
        print(f"Error processing the file: {e}")


if __name__ == "__main__":
    # Ensure the script is called with the correct input filename
    if len(sys.argv) != 2:
        print("Usage: python3 separate_logs.py <input_filename>")
        sys.exit(1)

    input_filename = sys.argv[1]
    process_file(input_filename)
