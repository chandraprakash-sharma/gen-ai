
import requests

url = "http://localhost:11434/api/generate"

system_prompt = """
You are a senior .NET developer.
Explain concepts in simple language.
Always include a practical C# example.
Keep your response under 150 words.
"""

user_prompt = "Explain Dependency Injection."

payload = {
    "model": "llama3.2",
    "system": system_prompt,
    "prompt": user_prompt,
    "stream": False
}

response = requests.post(url, json=payload)
response.raise_for_status()

result = response.json()

print("MODEL RESPONSE:")
print(result["response"])
