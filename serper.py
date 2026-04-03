import requests
import os
from dotenv import load_dotenv



load_dotenv()

headers = { 
    'X-API-KEY': os.getenv("SERPER_API_KEY"),
    "Content-Type": "application/json"
}

data = {
    "q": input("Enter your search query: "),
    "num": 2,
    "gl": "in",
    "hl": "en"
}

response = requests.post(
    "https://google.serper.dev/search",
    headers=headers,
    json=data
)

print(response.json())

