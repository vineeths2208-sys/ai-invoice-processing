
import fitz
import pytesseract
from PIL import Image
import io
from pathlib import Path


# Tesseract OCR location
pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)


def extract_invoice_pdf(pdf_path):
    """
    Extract text from one PDF invoice.
    Supports digital and scanned PDFs.
    Returns page-level text and metadata.
    """

    pdf_path = Path(pdf_path)

    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    document = fitz.open(pdf_path)

    extracted_pages = []

    try:
        for page_number, page in enumerate(document, start=1):

            # Try normal PDF text extraction
            text = page.get_text().strip()

            if len(text) >= 20:
                print(f"{pdf_path.name} | Page {page_number}: Digital PDF")
                page_text = text

            else:
                print(f"{pdf_path.name} | Page {page_number}: Scanned PDF")

                # Convert page into image
                pix = page.get_pixmap(dpi=300)
                image_bytes = pix.tobytes("png")
                image = Image.open(io.BytesIO(image_bytes))

                # Extract text using OCR
                page_text = pytesseract.image_to_string(
                    image,
                    lang="eng"
                ).strip()

            # Store text with metadata
            extracted_pages.append({
                "text": page_text,
                "metadata": {
                    "source": pdf_path.name,
                    "file_path": str(pdf_path),
                    "page": page_number
                }
            })

    finally:
        document.close()

    return extracted_pages


def extract_multiple_invoices(folder_path):
    """
    Extract text from all PDF invoices in a folder.
    """

    folder_path = Path(folder_path)

    if not folder_path.exists():
        raise FileNotFoundError(
            f"Folder not found: {folder_path}"
        )

    pdf_files = list(folder_path.glob("*.pdf"))

    if not pdf_files:
        print("No PDF invoices found.")
        return []

    all_pages = []

    for pdf_path in pdf_files:

        print(f"\nProcessing invoice: {pdf_path.name}")

        try:
            pages = extract_invoice_pdf(pdf_path)
            all_pages.extend(pages)

        except Exception as error:
            print(f"Error processing {pdf_path.name}: {error}")

    return all_pages


if __name__ == "__main__":

    upload_folder = "documents/uploads"

    extracted_data = extract_multiple_invoices(upload_folder)

    print("\nEXTRACTION RESULTS")
    print("------------------")

    for item in extracted_data:

        print("\nInvoice:", item["metadata"]["source"])
        print("Page:", item["metadata"]["page"])
        print(item["text"][:500])

    print("\nTotal pages extracted:", len(extracted_data))
