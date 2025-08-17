import requests, os

url = "https://api-inference.huggingface.co/models/mistralai/Mistral-7B-Instruct-v0.2"
headers = {"Authorization": f"Bearer {os.getenv('HF_API_KEY')}"}

response = requests.post(url, headers=headers, json={"inputs": "Hello from Mistral!"})
print("Status:", response.status_code)
print("Response:", response.text)
