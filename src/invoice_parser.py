
import re
import pandas as pd
from pdf_extractor import extract_text_from_pdf

pdf_path = "documents/sample_invoice.pdf"
text = extract_text_from_pdf(pdf_path)

def extract_field(pattern, text):
    match = re.search(pattern, text, re.IGNORECASE)
    return match.group(1).strip() if match else "Not Found"


# Extract invoice information
invoice_data = {
    "vendor": extract_field(r"([A-Z ]+)\n42 Innovation", text),
    "invoice_number": extract_field(
        r"Invoice Number:\s*\n?([A-Z0-9-]+)", text
    ),
    "invoice_date": extract_field(
        r"Invoice Date:\s*\n?([0-9A-Za-z-]+)", text
    ),
    "customer": extract_field(
        r"Bill To:\s*\n?(.+)", text
    ),
    "grand_total": extract_field(
        r"Grand Total \(INR\)\s*\n?([\d,]+\.\d{2})", text
    )
}

# Extract product rows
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

# Display invoice information
print("\nINVOICE INFORMATION")
print("-------------------")

for key, value in invoice_data.items():
    print(f"{key}: {value}")

# Display product information
df = pd.DataFrame(items)

print("\nPRODUCT DETAILS")
print("---------------")
print(df.to_string(index=False))

# Calculate totals
print("\nTOTAL VALIDATION")
print("----------------")

calculated_total = df["line_total"].sum()
invoice_total = float(
    invoice_data["grand_total"].replace(",", "")
)

print("Calculated total:", calculated_total)
print("Invoice grand total:", invoice_total)

if abs(calculated_total - invoice_total) < 0.01:
    print("Invoice total is correct")
else:
    print("Invoice total mismatch")

df.to_csv("data/processed/extracted_invoice_items.csv", index=False)

print("\nProduct details saved successfully!")
