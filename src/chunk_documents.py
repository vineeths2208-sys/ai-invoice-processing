
from pathlib import Path
from src.universal_pdf_extractor import extract_multiple_invoices


def create_chunks(text, chunk_size=500, overlap=100):
    """
    Split text into smaller overlapping chunks.
    """

    chunks = []

    start = 0

    while start < len(text):

        end = start + chunk_size

        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        start += chunk_size - overlap

    return chunks


def process_invoice_chunks(folder_path):

    extracted_pages = extract_multiple_invoices(folder_path)

    all_chunks = []

    for page_data in extracted_pages:

        text = page_data["text"]

        metadata = page_data["metadata"]

        chunks = create_chunks(text)

        for index, chunk in enumerate(chunks):

            all_chunks.append({
                "text": chunk,
                "metadata": {
                    "source": metadata["source"],
                    "file_path": metadata["file_path"],
                    "page": metadata["page"],
                    "chunk_id": index + 1
                }
            })

    return all_chunks


if __name__ == "__main__":

    chunks = process_invoice_chunks("documents/uploads")

    print("\nCHUNKING RESULTS")
    print("----------------")

    for chunk in chunks:

        print("\nMetadata:", chunk["metadata"])
        print("Text:", chunk["text"])

    print("\nTotal chunks created:", len(chunks))
