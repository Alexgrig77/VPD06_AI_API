import anthropic
from dotenv import load_dotenv
import os
# Загружаем переменные из .env файла
load_dotenv()


api_key = os.getenv("ANTHROPIC_API_KEY")

client = anthropic.Anthropic(
    api_key=api_key,
    base_url="https://api.proxyapi.ru/anthropic",
)

message = client.messages.create(
    model="claude-sonnet-4-5",
    max_tokens=2048,
    thinking = {
        "type": "enabled",
        "budget_tokens": 1500
    },
    messages=[
        {
            "role": "user",
            "content": [
                {
                    "type": "text",
                    "text": "Привет!"
                }
            ]
        }
    ]
)

