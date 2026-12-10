
import chromadb
from sentence_transformers import SentenceTransformer


# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")


# Connect to ChromaDB
client = chromadb.PersistentClient(
    path="data/chroma_db"
)

collection = client.get_collection(
    name="invoice_documents"
)


def retrieve_context(query, top_k=3):

    if collection.count() == 0:
        return []

    # Convert question into embedding
    query_embedding = model.encode(query).tolist()

    # Retrieve relevant invoice chunks
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=min(top_k, collection.count())
    )

    retrieved_data = []

    for index in range(len(results["documents"][0])):

        retrieved_data.append({
            "text": results["documents"][0][index],
            "source": results["metadatas"][0][index]["source"],
            "page": results["metadatas"][0][index]["page"],
            "distance": results["distances"][0][index]
        })

    return retrieved_data


if __name__ == "__main__":

    question = "What is the grand total?"

    results = retrieve_context(question)

    for result in results:
        print("\nInvoice:", result["source"])
        print("Page:", result["page"])
        print("Text:", result["text"])
