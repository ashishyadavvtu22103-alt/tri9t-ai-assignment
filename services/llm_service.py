import os

from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def generate_answer(context: str, question: str):

    prompt = f"""
You are an assistant for a medical device manual.

Context:
{context}

Question:
{question}

Answer only using the context.
If the answer is not present, say:
'Information not found in the document.'
"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2,
    )

    return response.choices[0].message.content