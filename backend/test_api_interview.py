import requests

response = requests.post(
    "http://127.0.0.1:8000/interview",
    params={
        "topic": "machine learning"
    }
)

print(response.status_code)
print(response.text)