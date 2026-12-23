import os
import requests

API_URL = "https://zbcr1xtvyhjfqg93.us-east-1.aws.endpoints.huggingface.cloud"
headers = {
	"Authorization": "Bearer " + os.environ["HF_TOKEN"],
	"Content-Type": "application/json"
}

def query(payload):
	response = requests.post(API_URL, headers=headers, json=payload)
	return response.json()
	
output = query({
	"inputs": "What is the immune system?",
})

print(output)
