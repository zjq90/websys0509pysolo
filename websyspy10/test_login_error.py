
import requests

url = "http://localhost:8000/api/v1/auth/login"

# Test wrong password
print("=== Testing wrong password ===")
data = {
    "username": "admin",
    "password": "wrongpassword"
}
try:
    response = requests.post(url, data=data)
    print(f"Status code: {response.status_code}")
    print(f"Response: {response.text}")
except Exception as e:
    print(f"Error: {e}")

# Test non-existent user
print("\n=== Testing non-existent user ===")
data = {
    "username": "nonexistent",
    "password": "admin123"
}
try:
    response = requests.post(url, data=data)
    print(f"Status code: {response.status_code}")
    print(f"Response: {response.text}")
except Exception as e:
    print(f"Error: {e}")
