
import requests

base_url = "http://localhost:8000/api/v1"

# First login
print("=== Step 1: Login ===")
login_data = {
    "username": "admin",
    "password": "admin123"
}
response = requests.post(f"{base_url}/auth/login", data=login_data)
print(f"Login status: {response.status_code}")
print(f"Login response: {response.text}")

token = response.json()["data"]["access_token"]
print(f"Token: {token[:50]}...")

# Test get current user info
print("\n=== Step 2: Get current user info ===")
headers = {
    "Authorization": f"Bearer {token}"
}
response = requests.get(f"{base_url}/auth/me", headers=headers)
print(f"Get user info status: {response.status_code}")
print(f"Get user info response: {response.text}")

# Test without token
print("\n=== Step 3: Test without token ===")
response = requests.get(f"{base_url}/auth/me")
print(f"Status: {response.status_code}")
print(f"Response: {response.text}")
