
import ollama

from src.retrieve_documents import retrieve_context


# Store conversation history during this session
conversation_history = []


def ask_invoice_question(question):

    # 1. Include previous questions to understand follow-ups
    previous_questions = [
        message["content"]
        for message in conversation_history
        if message["role"] == "user"
    ][-3:]

    retrieval_query = " ".join(
        previous_questions + [question]
    )

    # 2. Retrieve relevant invoice information
    results = retrieve_context(
        retrieval_query,
        top_k=5
    )

    if not results:
        answer = "I could not find relevant information in the uploaded invoices."
        conversation_history.append(
            {"role": "user", "content": question}
        )
        conversation_history.append(
            {"role": "assistant", "content": answer}
        )
        return answer

    # 3. Prepare invoice context
    context = ""

    for index, result in enumerate(results, start=1):

        context += f"""
Invoice {index}:
Source: {result['source']}
Page: {result['page']}

Content:
{result['text']}
"""

    # 4. Give instructions to the LLM
    system_prompt = f"""
You are an AI Invoice Assistant.

Answer using ONLY the invoice context provided.

Rules:
1. Do not invent invoice information.
2. Use conversation history to understand follow-up questions.
3. If information is unavailable, say:
   "I could not find this information in the uploaded invoices."
4. Mention relevant invoice filenames and page numbers.
5. For comparisons, use information from all relevant invoices.

INVOICE CONTEXT:
{context}
"""

    # 5. Build conversation messages
    messages = [
        {
            "role": "system",
            "content": system_prompt
        }
    ]

    # Keep recent conversation history
    messages.extend(conversation_history[-8:])

    messages.append({
        "role": "user",
        "content": question
    })

    # 6. Generate answer using Llama 3.2
    response = ollama.chat(
        model="llama3.2",
        messages=messages
    )

    answer = response["message"]["content"]

    # 7. Save conversation
    conversation_history.append({
        "role": "user",
        "content": question
    })

    conversation_history.append({
        "role": "assistant",
        "content": answer
    })

    return answer


if __name__ == "__main__":

    print("\nAI INVOICE ASSISTANT")
    print("--------------------")
    print("Type /reset to clear conversation.")
    print("Type /exit to stop.\n")

    while True:

        question = input("You: ").strip()

        if question.lower() == "/exit":
            print("Chat ended.")
            break

        if question.lower() == "/reset":
            conversation_history.clear()
            print("Conversation history cleared.\n")
            continue

        if not question:
            continue

        answer = ask_invoice_question(question)

        print("\nAI:", answer)
        print()
