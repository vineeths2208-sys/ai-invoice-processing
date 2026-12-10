
from sentence_transformers import SentenceTransformer
from src.chunk_documents import process_invoice_chunks


# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")


def generate_embeddings(chunks):

    texts = [
        chunk["text"]
        for chunk in chunks
    ]

    embeddings = model.encode(
        texts,
        convert_to_numpy=True
    )

    results = []

    for index, chunk in enumerate(chunks):

        results.append({
            "text": chunk["text"],
            "metadata": chunk["metadata"],
            "embedding": embeddings[index]
        })

    return results


if __name__ == "__main__":

    chunks = process_invoice_chunks("documents/uploads")

    results = generate_embeddings(chunks)

    print("\nEMBEDDING RESULTS")
    print("-----------------")

    for result in results:

        print("\nInvoice:", result["metadata"]["source"])
        print("Page:", result["metadata"]["page"])
        print("Vector dimensions:", len(result["embedding"]))

    print("\nTotal embeddings:", len(results))
