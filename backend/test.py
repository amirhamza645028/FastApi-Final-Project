import requests

url = "http://127.0.0.1:8000/v1/blogs"
params = {
    "page": 1,
    "size": 10
}

for i in range(1000000):
    response = requests.get(url, params=params)
    print(f"Request {i+1}: Status Code = {response.status_code}")
    print("-" * 40)
