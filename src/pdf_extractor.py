
import fitz

def extract_text_from_pdf(pdf_path):
    text = ""

    document = fitz.open(pdf_path)

    for page_number, page in enumerate(document, start=1):
        page_text = page.get_text()
        text += f"\n--- Page {page_number} ---\n"
        text += page_text

    document.close()

    return text


if __name__ == "__main__":
    pdf_path = "documents/sample_invoice.pdf"

    extracted_text = extract_text_from_pdf(pdf_path)

    print("EXTRACTED INVOICE TEXT")
    print("----------------------")
    print(extracted_text)
