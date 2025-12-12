import os
import uvicorn
import requests
import webbrowser
from fastapi import FastAPI, Request
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

CLIENT_ID = os.getenv("LINKEDIN_CLIENT_ID")
CLIENT_SECRET = os.getenv("LINKEDIN_CLIENT_SECRET")
REDIRECT_URI = "http://localhost:8000/callback"
SCOPE = "openid profile w_member_social email" 

if not CLIENT_ID or not CLIENT_SECRET:
    print("❌ Error: LINKEDIN_CLIENT_ID or LINKEDIN_CLIENT_SECRET not found in .env")
    print("Please add them and try again.")
    exit(1)

app = FastAPI()

@app.get("/")
def home():
    return "LinkedIn Auth Server is running. Please check your terminal."

@app.get("/callback")
def callback(code: str = None, error: str = None, error_description: str = None):
    if error:
        return f"Error: {error} - {error_description}"
    
    if not code:
        return "Error: No code received."

    # Exchange authorization code for access token
    token_url = "https://www.linkedin.com/oauth/v2/accessToken"
    data = {
        "grant_type": "authorization_code",
        "code": code,
        "redirect_uri": REDIRECT_URI,
        "client_id": CLIENT_ID,
        "client_secret": CLIENT_SECRET
    }
    
    headers = {"Content-Type": "application/x-www-form-urlencoded"}
    
    response = requests.post(token_url, data=data, headers=headers)
    
    if response.status_code != 200:
        return f"Error fetching token: {response.text}"
        
    token_data = response.json()
    access_token = token_data.get("access_token")
    
    if not access_token:
        return f"Error: No access token in response: {token_data}"

    # Fetch User URN (Profile ID)
    profile_url = "https://api.linkedin.com/v2/userinfo"
    profile_headers = {"Authorization": f"Bearer {access_token}"}
    
    profile_response = requests.get(profile_url, headers=profile_headers)
    
    if profile_response.status_code != 200:
        return f"Error fetching profile: {profile_response.text}"
        
    profile_data = profile_response.json()
    urn = profile_data.get("sub") # 'sub' is the unique user ID in OpenID Connect

    print("\n" + "="*50)
    print("✅ SUCCESS! Here are your credentials:")
    print(f"LINKEDIN_ACCESS_TOKEN={access_token}")
    print(f"LINKEDIN_URN=urn:li:person:{urn}")
    print("="*50 + "\n")
    
    return {
        "message": "Success! You can close this tab now.",
        "LINKEDIN_ACCESS_TOKEN": access_token,
        "LINKEDIN_URN": f"urn:li:person:{urn}"
    }

def start_server():
    print("Starting server...")
    # Construct Authorization URL
    auth_url = (
        f"https://www.linkedin.com/oauth/v2/authorization?"
        f"response_type=code&client_id={CLIENT_ID}&redirect_uri={REDIRECT_URI}&scope={SCOPE}"
    )
    
    print(f"\n👉 Please open this URL in your browser to authorize:\n{auth_url}\n")
    
    # Attempt to open browser automatically
    webbrowser.open(auth_url)
    
    uvicorn.run(app, host="localhost", port=8000)

if __name__ == "__main__":
    start_server()
