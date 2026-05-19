import os

from dotenv import load_dotenv
from groq import Groq

load_dotenv()

# Initialize the client
client = Groq(
    api_key=os.environ.get("GROQ_API_KEY"),
)

# Generate a response
chat_completion = client.chat.completions.create(
    messages=[
        {
            "role": "user",
            "content": "Explain how to use open source models with Groq in two sentences.",
        }
    ],
    model="llama-3.1-8b-instant",  # You can swap this with any supported open-source model
)

print(chat_completion.choices[0].message.content)
