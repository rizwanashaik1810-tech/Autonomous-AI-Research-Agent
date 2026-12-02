
from dotenv import load_dotenv
from groq import Groq
import os

# Load API key from .env
load_dotenv()

# Get API key
api_key = os.getenv("GROQ_API_KEY")

# Check API key
if not api_key:
    print("API key not found!")
else:
    print("API key loaded successfully!")

    # Connect to Groq
    client = Groq(api_key=api_key)

    # Send a question to AI
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "user",
                "content": "What is Artificial Intelligence? Explain in 3 sentences."
            }
        ]
    )

    # Display AI response
    print("\nAI Response:")
    print(response.choices[0].message.content)
