import os
import requests

class InstagramClient:
    def __init__(self):
        # Instagram Graph API requires Facebook authentication
        self.access_token = os.getenv("INSTAGRAM_ACCESS_TOKEN", "")
        self.account_id = os.getenv("INSTAGRAM_ACCOUNT_ID", "")
        self.api_version = "v19.0"
        self.base_url = f"https://graph.facebook.com/{self.api_version}"

        if not self.access_token or not self.account_id:
            print("[Instagram] Warning: Credentials not fully configured. Using mock client.")
            self.mock_mode = True
        else:
            self.mock_mode = False

    def post_photo(self, image_url: str, caption: str):
        if self.mock_mode:
            print(f"[Instagram] Mock posting photo from {image_url} with caption: {caption}")
            return {"status": "success", "platform": "instagram", "content": caption}

        try:
            # 1. Upload photo to get creation ID
            url = f"{self.base_url}/{self.account_id}/media"
            payload = {
                "image_url": image_url,
                "caption": caption,
                "access_token": self.access_token
            }
            response = requests.post(url, data=payload)
            response.raise_for_status()
            creation_id = response.json().get("id")

            # 2. Publish container with creation ID
            publish_url = f"{self.base_url}/{self.account_id}/media_publish"
            publish_payload = {
                "creation_id": creation_id,
                "access_token": self.access_token
            }
            publish_response = requests.post(publish_url, data=publish_payload)
            publish_response.raise_for_status()

            data = publish_response.json()
            print(f"[Instagram] Successfully posted photo: {data.get('id')}")
            return {"status": "success", "platform": "instagram", "id": data.get("id")}
        except Exception as e:
            print(f"[Instagram] Failed to post: {e}")
            raise e

    def get_comments(self, media_id: str):
        if self.mock_mode:
            print(f"[Instagram] Mock fetching comments for media {media_id}")
            return []
        return []

    def reply_to_comment(self, comment_id: str, content: str):
        if self.mock_mode:
            print(f"[Instagram] Mock replying to comment {comment_id} with: {content}")
            return {"status": "success", "platform": "instagram", "content": content}

        url = f"{self.base_url}/{comment_id}/replies"
        payload = {
            "message": content,
            "access_token": self.access_token
        }

        try:
            response = requests.post(url, data=payload)
            response.raise_for_status()
            data = response.json()
            return {"status": "success", "platform": "instagram", "id": data.get("id")}
        except Exception as e:
             print(f"[Instagram] Failed to reply: {e}")
             raise e
