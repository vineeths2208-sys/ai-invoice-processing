
import ollama
import chromadb
import json


# Connect to existing ChromaDB
client = chromadb.PersistentClient(
    path="data/chroma_db"
)

collection = client.get_collection(
    name="invoice_documents"
)


# ---------------------------------
# 1. Retrieve Invoice Content
# ---------------------------------

def get_invoice_content(invoice_name):

    results = collection.get(
        where={"source": invoice_name},
        include=["documents", "metadatas"]
    )

    documents = results["documents"]

    if not documents:
        return None

    invoice_text = "\n".join(documents)

    return invoice_text


# ---------------------------------
# 2. Invoice Summarization
# ---------------------------------

def summarize_invoice(invoice_name):

    invoice_text = get_invoice_content(invoice_name)

    if not invoice_text:
        return "Invoice not found in the database."

    prompt = f"""
You are an AI Invoice Assistant.

Summarize the following invoice.

Include:
1. Vendor name
2. Invoice number
3. Invoice date
4. Due date
5. Products or services
6. Grand total
7. Payment terms

Rules:
- Use only the provided invoice information.
- Do not invent missing details.
- Mention unavailable information.
- If payment terms conflict, clearly mention the conflict.

INVOICE CONTENT:
{invoice_text}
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


# ---------------------------------
# 3. Structured JSON Extraction
# ---------------------------------

def extract_invoice_json(invoice_name):

    invoice_text = get_invoice_content(invoice_name)

    if not invoice_text:
        return "Invoice not found in the database."

    prompt = f"""
Extract invoice information from the text.

Return ONLY valid JSON using these fields:

{{
    "vendor": null,
    "invoice_number": null,
    "invoice_date": null,
    "due_date": null,
    "grand_total": null,
    "currency": null,
    "payment_terms": null
}}

Rules:
- Do not invent missing information.
- Use null for unavailable values.
- grand_total must be a number or null.
- Preserve conflicting payment terms instead of choosing one.
- Return valid JSON only.

INVOICE:
{invoice_text}
"""

    response = ollama.chat(
        model="llama3.2",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        format="json"
    )

    try:

        extracted_data = json.loads(
            response["message"]["content"]
        )

        return extracted_data

    except json.JSONDecodeError:

        return "Could not generate valid JSON."


# ---------------------------------
# 4. Main Program
# ---------------------------------

if __name__ == "__main__":

    print("\nAI INVOICE PROCESSING SYSTEM")
    print("----------------------------")

    invoice_name = input(
        "\nEnter invoice filename: "
    ).strip()

    print("\nChoose an operation:")
    print("1. Invoice Summarization")
    print("2. Structured JSON Extraction")

    choice = input("\nEnter choice (1 or 2): ").strip()

    if choice == "1":

        summary = summarize_invoice(invoice_name)

        print("\nINVOICE SUMMARY")
        print("----------------")
        print(summary)

    elif choice == "2":

        data = extract_invoice_json(invoice_name)

        print("\nSTRUCTURED INVOICE DATA")
        print("-----------------------")

        if isinstance(data, dict):
            print(json.dumps(data, indent=4))
        else:
            print(data)

    else:

        print("Invalid choice. Please select 1 or 2.")
