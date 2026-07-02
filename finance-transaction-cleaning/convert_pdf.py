import os

import pdftables_api

# Set PDFTABLES_API_KEY in your environment before running this script.
conversion = pdftables_api.Client(os.environ["PDFTABLES_API_KEY"])

pdf_file_path = "pdf_files/statement.pdf"
output_file_path = "statement.csv"
conversion.csv(pdf_file_path, output_file_path)
