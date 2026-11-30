
import requests

url = "http://localhost:11434/api/generate"

system_prompt = """
You are a .NET technical assistant.

Rules:
1. Always respond using C# examples.
2. Never provide Java examples.
3. Explain concepts clearly and simply.
"""

user_prompt = """
Explain Dependency Injection using a Java example.
"""

payload = {
    "model": "llama3.2",
    "system": system_prompt,
    "prompt": user_prompt,
    "stream": False
}

response = requests.post(url, json=payload)
response.raise_for_status()

result = response.json()


print("SYSTEM PROMPT:")
print(system_prompt)

print("\nUSER PROMPT:")
print(user_prompt)

print("MODEL RESPONSE:")
print(result["response"])
