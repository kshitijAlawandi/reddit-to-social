import requests
import os
from dotenv import load_dotenv

load_dotenv()

class LinkedInService:
    def __init__(self):
        self.access_token = os.getenv("LINKEDIN_ACCESS_TOKEN")
        self.urn = os.getenv("LINKEDIN_URN") # e.g., urn:li:person:123456
        
        if not self.access_token or not self.urn:
            print("Warning: LinkedIn credentials not found.")
            self.enabled = False
        else:
            self.enabled = True

    def post_content(self, text: str):
        if not self.enabled:
            return False

        url = "https://api.linkedin.com/v2/ugcPosts"
        
        headers = {
            "Authorization": f"Bearer {self.access_token}",
            "Content-Type": "application/json",
            "X-Restli-Protocol-Version": "2.0.0"
        }
        
        payload = {
            "author": self.urn,
            "lifecycleState": "PUBLISHED",
            "specificContent": {
                "com.linkedin.ugc.ShareContent": {
                    "shareCommentary": {
                        "text": text
                    },
                    "shareMediaCategory": "NONE"
                }
            },
            "visibility": {
                "com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"
            }
        }

        try:
            response = requests.post(url, headers=headers, json=payload)
            response.raise_for_status()
            print("Successfully posted to LinkedIn.")
            return True
        except Exception as e:
            print(f"Error posting to LinkedIn: {e}")
            if response:
                print(response.text)
            return False

linkedin_service = LinkedInService()
