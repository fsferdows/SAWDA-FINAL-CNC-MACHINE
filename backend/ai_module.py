import os
from openai import OpenAI

class AIManager:
    def __init__(self):
        # The openai client will automatically look for OPENAI_API_KEY environment variable
        api_key = os.getenv("OPENAI_API_KEY", "your_openai_api_key")
        self.client = OpenAI(api_key=api_key)
        self.model = "gpt-4o-mini"

    def generate_post(self, topic: str, platform: str) -> str:
        prompt = f"Create an engaging and viral social media post about '{topic}' for {platform}. Include relevant emojis and hashtags."

        try:
            print(f"[AI] Generating post for {platform} on topic: {topic}")
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are a professional social media manager and content creator."},
                    {"role": "user", "content": prompt}
                ]
            )
            return response.choices[0].message.content
        except Exception as e:
            print(f"[AI] Error generating post: {e}")
            return f"Check out this awesome new update about {topic}! #{platform}"

    def generate_reply(self, comment: str, platform: str) -> str:
        prompt = f"Write a professional, friendly, and concise reply to this {platform} comment: '{comment}'"

        try:
            print(f"[AI] Generating reply to comment: {comment}")
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are the customer support representative for a popular brand. Keep your replies friendly, helpful, and concise."},
                    {"role": "user", "content": prompt}
                ]
            )
            return response.choices[0].message.content
        except Exception as e:
            print(f"[AI] Error generating reply: {e}")
            return "Thank you for your comment! We really appreciate your support."
