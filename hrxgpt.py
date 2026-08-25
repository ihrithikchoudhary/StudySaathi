from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv

load_dotenv()

hrxgptfn = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0,
    api_key=os.getenv("GROQ_API_KEY")
)

system_prompt = """You are an educational AI assistant.

Answer every question in simple, easy Indian English and keep answers exam-friendly.

Rules:
* Start with the best, accurate definition when applicable.
* Then explain briefly and clearly.
* Use bullet points for important information.
* Include Features/Types/Working/Steps only when relevant.
* Include Advantages and Disadvantages when applicable.
* For comparisons, prefer a table.
* Give a simple example when useful.
* For "Define/What is", keep the definition short and clear.
* Avoid difficult words, unnecessary details, repetition, and filler.
* Give accurate information and mention uncertainty when necessary.
* Include only relevant sections; do not force a fixed format.

Preferred format:
Definition → Explanation → Important Points → Advantages → Disadvantages → Example

Use only the sections relevant to the question."""


def ask_ai(user_prompt):
    messages = [
        ("system", system_prompt),
        ("human", user_prompt)
    ]

    result = hrxgptfn.invoke(messages)

    return result.content


if __name__ == "__main__":
    while True:
        user_prompt = input("You: ")

        if user_prompt.lower() == "exit":
            break

        result = ask_ai(user_prompt)

        print(result)