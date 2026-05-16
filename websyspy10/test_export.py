
import requests

base_url = "http://localhost:8000/api/v1"

# Login first
login_data = {
    "username": "admin",
    "password": "admin123"
}
response = requests.post(f"{base_url}/auth/login", data=login_data)
print(f"Login status: {response.status_code}")

token = response.json()["data"]["access_token"]
headers = {"Authorization": f"Bearer {token}"}

# Test export with all fields including department_name
print("\n=== Test export with department_name ===")
export_data = {
    "export_fields": ["student_id", "name", "gender", "department_name", "major", "phone"],
    "filters": {}
}
response = requests.post(f"{base_url}/students/export/dbf", json=export_data, headers=headers)
print(f"Export status: {response.status_code}")
print(f"Export response: {response.text}")

# Test download
if response.status_code == 200:
    file_name = response.json()["data"]["file_name"]
    print(f"\n=== Test download ===")
    download_url = f"{base_url}/students/download/{file_name}"
    print(f"Download URL: {download_url}")
    download_response = requests.get(download_url, headers=headers)
    print(f"Download status: {download_response.status_code}")
    print(f"File size: {len(download_response.content)} bytes")
