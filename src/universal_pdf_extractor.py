
import fitz
import pytesseract
from PIL import Image
import io

pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)


def extract_invoice_pdf(pdf_path):

    document = fitz.open(pdf_path)
    final_text = ""

    for page_number, page in enumerate(document, start=1):

        # First try normal PDF text extraction
        text = page.get_text().strip()

        if len(text) >= 20:
            print(f"Page {page_number}: Digital PDF detected")
            page_text = text

        else:
            print(f"Page {page_number}: Scanned PDF detected")
            
            # Convert page into image
            pix = page.get_pixmap(dpi=300)
            image_bytes = pix.tobytes("png")

            image = Image.open(io.BytesIO(image_bytes))

            # Extract text using OCR
            page_text = pytesseract.image_to_string(
                image,
                lang="eng"
            )

        final_text += (
            f"\n--- Page {page_number} ---\n"
            + page_text
        )

    document.close()

    return final_text


if __name__ == "__main__":

    pdf_path = "documents/sample_invoice.pdf"

    extracted_text = extract_invoice_pdf(pdf_path)

    print("\nFINAL EXTRACTED INVOICE TEXT")
    print("----------------------------")
    print(extracted_text)
