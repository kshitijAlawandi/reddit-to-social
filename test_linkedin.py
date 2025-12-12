import requests
import os
from dotenv import load_dotenv

load_dotenv()

ACCESS_TOKEN = os.getenv("LINKEDIN_ACCESS_TOKEN")
URN = os.getenv("LINKEDIN_URN")

def test_linkedin():
    print(f"Testing Token: {ACCESS_TOKEN[:10]}...")
    print(f"Testing URN: {URN}")

    # 1. Test /me endpoint
    url = "https://api.linkedin.com/v2/userinfo"
    headers = {"Authorization": f"Bearer {ACCESS_TOKEN}"}
    
    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        print("✅ Token is VALID.")
        data = response.json()
        print(f"User: {data.get('name')}")
        print(f"Sub (ID): {data.get('sub')}")
        
        expected_urn = f"urn:li:person:{data.get('sub')}"
        if URN == expected_urn:
            print("✅ URN matches.")
        else:
            print(f"❌ URN mismatch! Env: {URN}, Expected: {expected_urn}")
    else:
        print(f"❌ Token is INVALID. Status: {response.status_code}")
        print(response.text)

if __name__ == "__main__":
    test_linkedin()
