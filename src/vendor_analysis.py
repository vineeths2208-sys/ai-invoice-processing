
import chromadb
import ollama


client = chromadb.PersistentClient(
    path="data/chroma_db"
)

collection = client.get_collection(
    name="invoice_documents"
)


def get_vendor_invoice(invoice_name):

    results = collection.get(
        where={"source": invoice_name},
        include=["documents"]
    )

    documents = results["documents"]

    if not documents:
        return None

    return "\n".join(documents)


def compare_vendors():

    invoice_1 = get_vendor_invoice(
        "sample_invoice_1_digital.pdf"
    )

    invoice_2 = get_vendor_invoice(
        "sample_invoice_2_scanned.pdf"
    )

    if not invoice_1 or not invoice_2:
        return "One or both invoices were not found."

    prompt = f"""
You are an AI Financial Analysis Assistant.

Compare these two invoices.

INVOICE 1:
{invoice_1}

INVOICE 2:
{invoice_2}

Tasks:
1. Identify both vendors.
2. Identify both invoice numbers.
3. Compare their grand totals.
4. Calculate the difference.
5. Identify which invoice has the higher total.

Rules:
- Use only the provided invoice information.
- Do not invent values.
- If an amount is unavailable, mention it.
- Clearly show the currency.
"""

    response = ollama.chat(
        model="llama3.2",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]


if __name__ == "__main__":

    result = compare_vendors()

    print("\nVENDOR COMPARISON")
    print("-----------------")
    print(result)

