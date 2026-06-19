import requests
url = "https://api-inference.huggingface.co/models/facebook/blenderbot-400M-distill"
response = requests.post(url, json={"inputs": "what is the time?"})
print(response.json())
