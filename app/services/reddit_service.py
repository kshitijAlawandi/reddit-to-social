import praw
import os
from dotenv import load_dotenv

load_dotenv()

class RedditService:
    def __init__(self):
        self.client_id = os.getenv("REDDIT_CLIENT_ID")
        self.client_secret = os.getenv("REDDIT_CLIENT_SECRET")
        self.user_agent = os.getenv("REDDIT_USER_AGENT", "reddit_to_social_app")
        
        if not self.client_id or not self.client_secret:
            print("Warning: Reddit credentials not found in environment variables.")
            self.reddit = None
        else:
            self.reddit = praw.Reddit(
                client_id=self.client_id,
                client_secret=self.client_secret,
                user_agent=self.user_agent
            )

    def get_top_posts(self, subreddit_name: str, limit: int = 5):
        if not self.reddit:
            return []
        
        try:
            subreddit = self.reddit.subreddit(subreddit_name)
            posts = []
            # Fetch top posts of the day
            for post in subreddit.top(time_filter="day", limit=limit):
                posts.append({
                    "reddit_id": post.id,
                    "title": post.title,
                    "url": post.url,
                    "content": post.selftext or post.url, # Use URL if selftext is empty (e.g. link posts)
                    "score": post.score,
                    "created_utc": post.created_utc
                })
            return posts
        except Exception as e:
            print(f"Error fetching posts from r/{subreddit_name}: {e}")
            return []

reddit_service = RedditService()
