
import ollama


def ask_llm(question):

    response = ollama.chat(
        model="llama3.2",
        messages=[
            {
                "role": "user",
                "content": question
            }
        ]
    )

    return response["message"]["content"]


if __name__ == "__main__":

    answer = ask_llm(
        "What is AI invoice processing?"
    )

    print("\nLLM RESPONSE:")
    print(answer)
