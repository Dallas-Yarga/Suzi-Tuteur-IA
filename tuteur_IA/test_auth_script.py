
import requests
import sys

BASE_URL = "http://localhost:8000/api/v1"

def test_auth():
    print("Testing Registration...")
    reg_data = {
        "username": "debuguser",
        "password": "debugpassword123",
        "email": "debug@example.com",
        "niveau_scolaire": "intermediaire"
    }
    try:
        r = requests.post(f"{BASE_URL}/students/", json=reg_data)
        print(f"Register Status: {r.status_code}")
        print(f"Register Response: {r.text}")
    except Exception as e:
        print(f"Register Failed: {e}")

    print("\nTesting Login...")
    login_data = {
        "username": "debuguser",
        "password": "debugpassword123"
    }
    try:
        r = requests.post(f"{BASE_URL}/auth/login/", json=login_data)
        print(f"Login Status: {r.status_code}")
        print(f"Login Response: {r.text}")
    except Exception as e:
        print(f"Login Failed: {e}")

if __name__ == "__main__":
    test_auth()
