
import requests

url = "http://localhost:8000/api/v1/auth/login"
data = {
    "username": "admin",
    "password": "admin123"
}

print("Sending login request...")
try:
    response = requests.post(url, data=data)
    print(f"Status code: {response.status_code}")
    print(f"Response headers: {dict(response.headers)}")
    print(f"Response text: {response.text}")
except Exception as e:
    print(f"Error: {e}")
