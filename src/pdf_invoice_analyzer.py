
import re
import pandas as pd

from universal_pdf_extractor import extract_invoice_pdf

pdf_path = "documents/uploaded_invoice.pdf"

text = extract_invoice_pdf(pdf_path)


def extract_field(pattern):
    match = re.search(pattern, text, re.IGNORECASE)
    return match.group(1).strip() if match else None


# Extract invoice information
vendor = extract_field(r"([A-Z ]+)\n42 Innovation")
invoice_number = extract_field(
    r"Invoice Number:\s*\n?([A-Z0-9-]+)"
)
invoice_date = extract_field(
    r"Invoice Date:\s*\n?([0-9A-Za-z-]+)"
)
grand_total_text = extract_field(
    r"Grand Total \(INR\)\s*\n?([\d,]+\.\d{2})"
)

# Extract product line items
pattern = (
    r"(Laptop stand|USB-C hub|Wireless mouse)\s*\n"
    r"(\d+)\s*\n"
    r"([\d,]+\.\d{2})\s*\n"
    r"([\d,]+\.\d{2})\s*\n"
    r"([\d,]+\.\d{2})"
)

matches = re.findall(pattern, text, re.IGNORECASE)

items = []

for match in matches:
    items.append({
        "product": match[0],
        "quantity": int(match[1]),
        "unit_price": float(match[2].replace(",", "")),
        "tax": float(match[3].replace(",", "")),
        "line_total": float(match[4].replace(",", ""))
    })

if not items or grand_total_text is None:
    raise ValueError("Could not extract invoice items or grand total.")

# Calculate totals
items_df = pd.DataFrame(items)

calculated_total = items_df["line_total"].sum()
grand_total = float(grand_total_text.replace(",", ""))

# Validate invoice
difference = abs(calculated_total - grand_total)

if difference <= 0.01:
    status = "Valid"
else:
    status = "Needs Review - Incorrect Total"

# Display report
print("\nPDF INVOICE VALIDATION REPORT")
print("----------------------------")

print("Vendor:", vendor)
print("Invoice Number:", invoice_number)
print("Invoice Date:", invoice_date)

print("\nProduct Details:")
print(items_df.to_string(index=False))

print("\nCalculated Total:", calculated_total)
print("PDF Grand Total:", grand_total)
print("Difference:", difference)
print("Final Status:", status)

# Save report
report = pd.DataFrame([{
    "vendor": vendor,
    "invoice_number": invoice_number,
    "date": invoice_date,
    "calculated_total": calculated_total,
    "grand_total": grand_total,
    "difference": difference,
    "final_status": status
}])

report.to_csv(
    "outputs/pdf_invoice_validation_report.csv",
    index=False
)

print("\nPDF validation report saved successfully!")
