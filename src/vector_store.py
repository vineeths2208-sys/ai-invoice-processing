
import chromadb

from src.create_embeddings import generate_embeddings
from src.chunk_documents import process_invoice_chunks


# Create persistent ChromaDB database
client = chromadb.PersistentClient(
    path="data/chroma_db"
)

# Create or access collection
collection = client.get_or_create_collection(
    name="invoice_documents"
)


def store_invoice_embeddings(embedded_chunks):

    ids = []
    documents = []
    metadatas = []
    embeddings = []

    for item in embedded_chunks:

        metadata = item["metadata"]

        # Unique ID for every invoice page chunk
        chunk_id = (
            f'{metadata["source"]}_'
            f'{metadata["page"]}_'
            f'{metadata["chunk_id"]}'
        )

        ids.append(chunk_id)
        documents.append(item["text"])
        metadatas.append(metadata)
        embeddings.append(item["embedding"].tolist())

    # Upsert prevents duplicate IDs
    collection.upsert(
        ids=ids,
        documents=documents,
        metadatas=metadatas,
        embeddings=embeddings
    )

    print("Invoice embeddings stored successfully!")


if __name__ == "__main__":

    chunks = process_invoice_chunks("documents/uploads")

    embedded_chunks = generate_embeddings(chunks)

    store_invoice_embeddings(embedded_chunks)

    print("Total records in ChromaDB:", collection.count())
