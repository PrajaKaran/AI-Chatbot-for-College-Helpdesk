from g4f.client import Client
client = Client()
response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[{"role": "user", "content": "What is the time?"}],
)
print("RESPONSE:", response.choices[0].message.content)
