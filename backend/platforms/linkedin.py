import os
import requests

class LinkedInClient:
    def __init__(self):
        self.access_token = os.getenv("LINKEDIN_ACCESS_TOKEN", "")
        self.person_urn = os.getenv("LINKEDIN_PERSON_URN", "")
        self.base_url = "https://api.linkedin.com/v2"

        if not self.access_token or not self.person_urn:
            print("[LinkedIn] Warning: Credentials not configured. Using mock client.")
            self.mock_mode = True
        else:
            self.mock_mode = False
            self.headers = {
                "Authorization": f"Bearer {self.access_token}",
                "X-Restli-Protocol-Version": "2.0.0",
                "Content-Type": "application/json"
            }

    def post_update(self, content: str):
        if self.mock_mode:
            print(f"[LinkedIn] Mock posting update: {content}")
            return {"status": "success", "platform": "linkedin", "content": content}

        url = f"{self.base_url}/ugcPosts"
        payload = {
            "author": self.person_urn,
            "lifecycleState": "PUBLISHED",
            "specificContent": {
                "com.linkedin.ugc.ShareContent": {
                    "shareCommentary": {
                        "text": content
                    },
                    "shareMediaCategory": "NONE"
                }
            },
            "visibility": {
                "com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"
            }
        }

        try:
            response = requests.post(url, headers=self.headers, json=payload)
            response.raise_for_status()
            data = response.json()
            print(f"[LinkedIn] Successfully posted update: {data.get('id')}")
            return {"status": "success", "platform": "linkedin", "id": data.get("id")}
        except Exception as e:
            print(f"[LinkedIn] Failed to post: {e}")
            raise e

    def get_comments(self, post_urn: str):
        if self.mock_mode:
            print(f"[LinkedIn] Mock fetching comments for post {post_urn}")
            return []
        return []

    def reply_to_comment(self, comment_urn: str, content: str):
        if self.mock_mode:
            print(f"[LinkedIn] Mock replying to comment {comment_urn} with: {content}")
            return {"status": "success", "platform": "linkedin", "content": content}
        return {"status": "success", "platform": "linkedin", "content": content}
