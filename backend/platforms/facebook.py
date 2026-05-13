import os
import requests

class FacebookClient:
    def __init__(self):
        self.access_token = os.getenv("FACEBOOK_ACCESS_TOKEN", "")
        self.page_id = os.getenv("FACEBOOK_PAGE_ID", "")
        self.api_version = "v19.0"
        self.base_url = f"https://graph.facebook.com/{self.api_version}"

        if not self.access_token or not self.page_id:
            print("[Facebook] Warning: Credentials not fully configured. Using mock client.")
            self.mock_mode = True
        else:
            self.mock_mode = False

    def post_to_page(self, content: str):
        if self.mock_mode:
            print(f"[Facebook] Mock posting to page: {content}")
            return {"status": "success", "platform": "facebook", "content": content}

        url = f"{self.base_url}/{self.page_id}/feed"
        payload = {
            "message": content,
            "access_token": self.access_token
        }

        try:
            response = requests.post(url, data=payload)
            response.raise_for_status()
            data = response.json()
            print(f"[Facebook] Successfully posted to page: {data.get('id')}")
            return {"status": "success", "platform": "facebook", "id": data.get("id")}
        except Exception as e:
            print(f"[Facebook] Failed to post: {e}")
            raise e

    def get_comments(self):
        # Implementation for getting comments from page posts
        if self.mock_mode:
            print("[Facebook] Mock fetching comments")
            return []
        return []

    def reply_to_comment(self, comment_id: str, content: str):
        if self.mock_mode:
            print(f"[Facebook] Mock replying to comment {comment_id} with: {content}")
            return {"status": "success", "platform": "facebook", "content": content}

        url = f"{self.base_url}/{comment_id}/comments"
        payload = {
            "message": content,
            "access_token": self.access_token
        }

        try:
            response = requests.post(url, data=payload)
            response.raise_for_status()
            data = response.json()
            return {"status": "success", "platform": "facebook", "id": data.get("id")}
        except Exception as e:
            print(f"[Facebook] Failed to reply: {e}")
            raise e
