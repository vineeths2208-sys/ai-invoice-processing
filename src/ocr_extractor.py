
import fitz
import pytesseract
from PIL import Image
import io

# Tesseract installation path
pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)

def extract_scanned_pdf(pdf_path):

    document = fitz.open(pdf_path)

    extracted_text = ""

    for page_number, page in enumerate(document, start=1):

        # Convert PDF page into an image
        pix = page.get_pixmap(dpi=300)

        image_bytes = pix.tobytes("png")

        image = Image.open(io.BytesIO(image_bytes))

        # Extract text using OCR
        page_text = pytesseract.image_to_string(
            image,
            lang="eng"
        )

        extracted_text += (
            f"\n--- Page {page_number} ---\n"
            + page_text
        )

    document.close()

    return extracted_text


if __name__ == "__main__":

    pdf_path = "documents/sample_invoice.pdf"

    text = extract_scanned_pdf(pdf_path)

    print("\nOCR EXTRACTED TEXT")
    print("------------------")
    print(text)
