"""
python3 '/mnt/c/_lib/data/_scripts_/py/_projects/csv/log_files/separate_logs.py' xaa.txt
"""


import re
import sys

def process_file(input_file):
    # Create five output files
    output_files = {
        'start_http': open(f"{input_file}_start_http.txt", 'w'),
        'contain_http': open(f"{input_file}_contain_http.txt", 'w'),
        'start_android': open(f"{input_file}_start_android.txt", 'w'),
        'contain_android': open(f"{input_file}_contain_android.txt", 'w'),
        'no_http_or_android': open(f"{input_file}_no_http_OR_android.txt", 'w')
    }

    try:
        # Try different encodings and handle errors if any
        with open(input_file, 'r', encoding='utf-8', errors='ignore') as f:
            for line in f:
                line = line.strip()
                if line.startswith('http'):
                    output_files['start_http'].write(line + '\n')
                elif 'http' in line:
                    output_files['contain_http'].write(line + '\n')

                if line.startswith('android'):
                    output_files['start_android'].write(line + '\n')
                elif 'android' in line:
                    output_files['contain_android'].write(line + '\n')

                if 'http' not in line and 'android' not in line:
                    output_files['no_http_or_android'].write(line + '\n')

    finally:
        # Close all output files after processing
        for file in output_files.values():
            file.close()

if __name__ == "__main__":
    # Ensure the script is called with the correct input filename
    if len(sys.argv) != 2:
        print("Usage: python3 separate_logs.py <input_filename>")
        sys.exit(1)

    input_filename = sys.argv[1]
    process_file(input_filename)
