import google.generativeai as genai
from google.generativeai.types import HarmCategory, HarmBlockThreshold
import os
from dotenv import load_dotenv

load_dotenv()

class AIService:
    def __init__(self):
        self.api_key = os.getenv("GEMINI_API_KEY")
        if not self.api_key:
            print("Warning: Gemini API key not found.")
            self.model = None
        else:
            genai.configure(api_key=self.api_key)
            self.model = genai.GenerativeModel('gemini-flash-latest')
            self.safety_settings = {
                HarmCategory.HARM_CATEGORY_HARASSMENT: HarmBlockThreshold.BLOCK_NONE,
                HarmCategory.HARM_CATEGORY_HATE_SPEECH: HarmBlockThreshold.BLOCK_NONE,
                HarmCategory.HARM_CATEGORY_SEXUALLY_EXPLICIT: HarmBlockThreshold.BLOCK_NONE,
                HarmCategory.HARM_CATEGORY_DANGEROUS_CONTENT: HarmBlockThreshold.BLOCK_NONE,
            }

    def generate_content(self, posts: list):
        if not self.model:
            return None, None

        # Prepare the prompt
        posts_text = ""
        for i, post in enumerate(posts):
            posts_text += f"{i+1}. Title: {post['title']}\n   Content/URL: {post['content']}\n\n"

        prompt = f"""
        You are a professional social media manager and newsletter writer.
        Here are the top trending posts from Reddit:

        {posts_text}

        Task 1: Write a short, engaging LinkedIn post (max 200 words) summarizing these trends. It should be professional yet catchy. Use bullet points if necessary.
        Task 2: Write a detailed newsletter (approx 500-800 words) analyzing these trends, providing insights, and summarizing the key discussions.

        Output Format:
        ---LINKEDIN START---
        [LinkedIn Post Content Here]
        ---LINKEDIN END---
        ---NEWSLETTER START---
        [Newsletter Content Here]
        ---NEWSLETTER END---
        """

        try:
            response = self.model.generate_content(prompt, safety_settings=self.safety_settings)
            text = response.text
            
            linkedin_post = text.split("---LINKEDIN START---")[1].split("---LINKEDIN END---")[0].strip()
            newsletter = text.split("---NEWSLETTER START---")[1].split("---NEWSLETTER END---")[0].strip()
            
            return linkedin_post, newsletter
        except Exception as e:
            print(f"Error generating content with Gemini: {e}")
            return None, None

ai_service = AIService()
