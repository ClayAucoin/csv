"""
python 'C:/_lib/data/_scripts_/py/_projects/csv/pdftocsv/pdftocsv.py'

"""


import pdfplumber
import pandas as pd

with pdfplumber.open("C:/_lib/Maritza.lib/1_real.pdf") as pdf:
    page = pdf.pages[0]
    table = page.extract_table()
    df = pd.DataFrame(table[1:], columns=table[0])
    df.to_csv("C:/_lib/Maritza.lib/1_real.csv", index=False)
