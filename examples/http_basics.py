import requests

url = "https://example.com"

response = requests.get(url, timeout=10)

print("Status Code:", response.status_code)
print("URL:", response.url)
print("Content Type:", response.headers.get("Content-Type"))

print("\nHTML Content:")
print(response.text)
