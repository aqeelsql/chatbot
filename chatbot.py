import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY")
MODEL = os.getenv("OPENROUTER_MODEL", "openrouter/free")

if not API_KEY:
    raise ValueError("OPENROUTER_API_KEY is missing in .env file")

URL = "https://openrouter.ai/api/v1/chat/completions"

messages = [
    {
        "role": "system",
        "content": "You are a helpful student assistant. Give clear and simple answers."
    }
]

print("=" * 50)
print("Terminal AI Chatbot using OpenRouter")
print("Type 'exit' to quit")
print("=" * 50)

while True:
    user_input = input("\nYou: ")

    if user_input.lower() in ["exit", "quit", "bye"]:
        print("Bot: Goodbye!")
        break

    messages.append({
        "role": "user",
        "content": user_input
    })

    try:
        response = requests.post(
            URL,
            headers={
                "Authorization": f"Bearer {API_KEY}",
                "Content-Type": "application/json",
            },
            json={
                "model": MODEL,
                "messages": messages
            },
            timeout=30
        )

        if response.status_code != 200:
            print("Bot: Error:", response.text)
            continue

        data = response.json()
        bot_reply = data["choices"][0]["message"]["content"]

        print("\nBot:", bot_reply)

        messages.append({
            "role": "assistant",
            "content": bot_reply
        })

    except Exception as e:
        print("Bot: Something went wrong:", e)