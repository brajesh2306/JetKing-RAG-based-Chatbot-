# app/test_api.py
import requests

url = "http://127.0.0.1:8000/rag_query"
payload = {"query": "What is the duration of the AI course?"}

response = requests.post(url, json=payload)

print("Status Code:", response.status_code)
print("Response JSON:", response.json())
