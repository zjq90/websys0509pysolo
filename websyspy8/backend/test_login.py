from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

try:
    response = client.post(
        "/api/auth/login",
        data={"username": "admin", "password": "admin123"}
    )
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.text}")
    if response.status_code == 200:
        print("Login successful!")
    else:
        print("Login failed!")
except Exception as e:
    import traceback
    print(f"Error: {type(e).__name__}: {e}")
    traceback.print_exc()
