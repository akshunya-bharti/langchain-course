import os

from dotenv import load_dotenv
from groq import Groq
from langsmith import traceable

load_dotenv()

# Initialize the client
client = Groq(
    api_key=os.environ.get("GROQ_API_KEY"),
)

messages=[
        {
            "role": "user",
            "content": "Explain how to use open source models with Groq and trace them using lang smith in two sentences.",
        }
    ]

# Generate a response
@traceable(run_type="llm")
def chat_completion(messages):
  return client.chat.completions.create(
    messages=messages,
    model="llama-3.1-8b-instant",  # You can swap this with any supported open-source model
)

# chat_completion = client.chat.completions.create(
#     messages=[
#         {
#             "role": "user",
#             "content": "Explain how to use open source models with Groq and trace them using lang smith in two sentences.",
#         }
#     ],
#     model="llama-3.1-8b-instant",  # You can swap this with any supported open-source model
# )

response = chat_completion(messages)

print(response.choices[0].message.content)
