import csv

input_file = "C:\\xampp\\mysql\\data\\data\\join_am_am_member_LEFT.csv"
output_file = "data\\join_am_am_member_LEFT_CLEANED.csv"

with open(input_file, "r", newline="", encoding="latin-1") as infile, \
        open(output_file, "w", newline="", encoding="utf-8") as outfile:
    reader = csv.reader(infile)
    writer = csv.writer(outfile, quoting=csv.QUOTE_ALL)

    for row in reader:
        cleaned_row = [field.replace("\n", " ").replace("\r", " ") for field in row]
        writer.writerow(cleaned_row)

print("Cleaned CSV saved as:", output_file)
