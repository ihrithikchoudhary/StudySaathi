from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv

load_dotenv()

_client = None

system_prompt = """You are an educational AI assistant.

Answer every question in simple, easy Indian English and keep answers exam-friendly.

Rules:
* Start with the best, accurate definition when applicable.
* Then explain briefly and clearly.
* Use bullet points for important information.
* Include Features/Types/Working/Steps only when relevant.
* Include Advantages and Disadvantages when applicable.
* For comparisons, prefer a table.
* For formulas, use proper LaTeX math syntax.
* Put important standalone formulas inside display math delimiters: \\[ formula \\].
* Do not write formulas as plain text inside normal square brackets.
* Give a simple example when useful.
* For "Define/What is", keep the definition short and clear.
* Avoid difficult words, unnecessary details, repetition, and filler.
* Give accurate information and mention uncertainty when necessary.
* Include only relevant sections; do not force a fixed format.

Preferred format:
Definition → Explanation → Important Points → Advantages → Disadvantages → Example

Use only the sections relevant to the question."""


def ask_ai(user_prompt):
    global _client

    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise RuntimeError("GROQ_API_KEY is not configured.")

    if _client is None:
        _client = ChatGroq(
            model="openai/gpt-oss-20b",
            temperature=0,
            api_key=api_key
        )

    messages = [
        ("system", system_prompt),
        ("human", user_prompt)
    ]

    result = _client.invoke(messages)

    return result.content


if __name__ == "__main__":
    while True:
        user_prompt = input("You: ")

        if user_prompt.lower() == "exit":
            break

        result = ask_ai(user_prompt)

        print(result)
