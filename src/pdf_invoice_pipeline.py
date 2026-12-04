
import re
import pandas as pd

from universal_pdf_extractor import extract_invoice_pdf


pdf_path = "documents/sample_invoice.pdf"

# Extract PDF text
text = extract_invoice_pdf(pdf_path)


def extract_field(pattern):
    match = re.search(pattern, text, re.IGNORECASE)
    return match.group(1).strip() if match else "Not Found"


# Extract invoice details
invoice = {
    "vendor": extract_field(r"([A-Z ]+)\n42 Innovation"),
    "invoice_number": extract_field(
        r"Invoice Number:\s*\n?([A-Z0-9-]+)"
    ),
    "invoice_date": extract_field(
        r"Invoice Date:\s*\n?([0-9A-Za-z-]+)"
    ),
    "customer": extract_field(
        r"Bill To:\s*\n?(.+)"
    ),
    "grand_total": extract_field(
        r"Grand Total \(INR\)\s*\n?([\d,]+\.\d{2})"
    )
}

print("\nEXTRACTED INVOICE INFORMATION")
print("-----------------------------")

for key, value in invoice.items():
    print(f"{key}: {value}")


# Save invoice information
df = pd.DataFrame([invoice])

df.to_csv(
    "data/processed/pdf_invoice_report.csv",
    index=False
)

print("\nPDF invoice report saved successfully!")
