"""
python3 '/mnt/c/_lib/data/_scripts_/py/_projects/csv/log_files/process_log_files.py' testfile.txt
"""

import re
import sys


# Function to detect the most likely delimiter in a line
def detect_delimiter(line):
    possible_delimiters = ['\t', '|', ', ', ',', ':', ';', ' ']
    delimiter_counts = {delimiter: line.count(delimiter) for delimiter in possible_delimiters}
    return max(delimiter_counts, key=delimiter_counts.get, default=None)


# Function to check if a string is an email
def is_email(string):
    # Basic regex to check for an email pattern (e.g., user@domain.com)
    email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    return re.match(email_pattern, string) is not None


# Function to process each line and split it correctly
def process_line(line):
    # Detect delimiter
    delimiter = detect_delimiter(line)

    # Updated regex pattern to match any valid URL (including those with spaces or without http/https/ android prefix)
    url_pattern = r'(https?://[^\s]+|android://[^\s]+|[a-zA-Z0-9][a-zA-Z0-9\.\-]*[a-zA-Z0-9]\.[a-zA-Z]{2,}[^\s]*)'

    # Find all matches for URLs
    urls = re.findall(url_pattern, line)

    # If a URL is found, we will reorder the columns
    if urls:
        # Normalize any spaces around the URL
        for idx, url in enumerate(urls):
            url = url.strip()  # Strip spaces from the URL before replacing
            line = line.replace(url, f"{{URL{idx}}}")

        # Now split the line by the detected delimiter
        if delimiter:
            parts = line.split(delimiter)
        else:
            parts = [line]

        # Restore URLs by replacing placeholders back with the actual URLs
        for idx, url in enumerate(urls):
            parts = [part.replace(f"{{URL{idx}}}", url.strip()) for part in parts]

        # Ensure the first column is the URL
        url_parts = [url for url in parts if
                     re.match(r'http[s]?://|android://|[a-zA-Z0-9][a-zA-Z0-9\.\-]*[a-zA-Z0-9]\.[a-zA-Z]{2,}', url)]
        other_parts = [part for part in parts if
                       not re.match(r'http[s]?://|android://|[a-zA-Z0-9][a-zA-Z0-9\.\-]*[a-zA-Z0-9]\.[a-zA-Z]{2,}',
                                    part)]

        # Create the correctly formatted line with the URL first, followed by other parts
        return ','.join(url_parts + other_parts)
    else:
        # If no URL, return the line as is (after splitting by the delimiter)
        if delimiter:
            parts = line.split(delimiter)
        else:
            parts = [line]
        # Replace any delimiter with a comma
        return ','.join(parts)


# Function to process the file and create the two output files
def process_file(input_file):
    output_with_url = open(f"{input_file}_with_url.csv", 'w')
    output_no_url = open(f"{input_file}_no_url.csv", 'w')

    try:
        with open(input_file, 'r', encoding='utf-8', errors='ignore') as f:
            for line in f:
                line = line.strip()
                processed_line = process_line(line)

                # Check if the processed line contains a URL and ensure it's not an email address
                if re.search(r'http[s]?://|android://|[a-zA-Z0-9][a-zA-Z0-9\.\-]*[a-zA-Z0-9]\.[a-zA-Z]{2,}',
                             processed_line) and not any(is_email(part) for part in processed_line.split()):
                    output_with_url.write(processed_line + '\n')
                else:
                    output_no_url.write(processed_line + '\n')

        print(f"File processed successfully: {input_file}")

    except Exception as e:
        print(f"Error processing the file: {e}")

    finally:
        # Close output files
        output_with_url.close()
        output_no_url.close()


if __name__ == "__main__":
    # Ensure the script is called with the correct input filename
    if len(sys.argv) != 2:
        print("Usage: python3 process.py <input_filename>")
        sys.exit(1)

    input_filename = sys.argv[1]
    process_file(input_filename)
