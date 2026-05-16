
import requests

base_url = "http://localhost:8000/api/v1"

# Login first
login_data = {
    "username": "admin",
    "password": "admin123"
}
response = requests.post(f"{base_url}/auth/login", data=login_data)
token = response.json()["data"]["access_token"]
headers = {"Authorization": f"Bearer {token}"}

# Test get students
print("=== Test get students list ===")
response = requests.get(f"{base_url}/students", headers=headers)
print(f"Status: {response.status_code}")
print(f"Response: {response.text[:200]}...")

# Test get single student
print("\n=== Test get single student ===")
response = requests.get(f"{base_url}/students/1", headers=headers)
print(f"Status: {response.status_code}")
print(f"Response: {response.text}")

# Test get non-existent student
print("\n=== Test get non-existent student ===")
response = requests.get(f"{base_url}/students/99999", headers=headers)
print(f"Status: {response.status_code}")
print(f"Response: {response.text}")
