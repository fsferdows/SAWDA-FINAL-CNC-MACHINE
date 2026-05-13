import os
import tweepy

class TwitterClient:
    def __init__(self):
        # Authenticate using Twitter API v2 credentials
        self.api_key = os.getenv("TWITTER_API_KEY", "")
        self.api_secret = os.getenv("TWITTER_API_SECRET", "")
        self.access_token = os.getenv("TWITTER_ACCESS_TOKEN", "")
        self.access_secret = os.getenv("TWITTER_ACCESS_SECRET", "")
        self.bearer_token = os.getenv("TWITTER_BEARER_TOKEN", "")

        if self.bearer_token and self.api_key:
            self.client = tweepy.Client(
                bearer_token=self.bearer_token,
                consumer_key=self.api_key,
                consumer_secret=self.api_secret,
                access_token=self.access_token,
                access_token_secret=self.access_secret,
                wait_on_rate_limit=True
            )
        else:
            self.client = None
            print("[Twitter] Warning: Credentials not fully configured. Using mock client.")

    def post_tweet(self, content: str):
        if not self.client:
            print(f"[Twitter] Mock posting tweet: {content}")
            return {"status": "success", "platform": "twitter", "content": content}

        try:
            response = self.client.create_tweet(text=content)
            print(f"[Twitter] Successfully posted tweet: {response.data['id']}")
            return {"status": "success", "platform": "twitter", "id": response.data['id']}
        except Exception as e:
            print(f"[Twitter] Failed to post tweet: {e}")
            raise e

    def get_mentions(self):
        if not self.client:
            print("[Twitter] Mock fetching mentions")
            return []

        try:
            # Note: This requires getting the user ID first
            # Simplified for demonstration
            my_user = self.client.get_me()
            if not my_user.data:
                return []

            my_id = my_user.data.id
            mentions = self.client.get_users_mentions(id=my_id, max_results=5)

            if not mentions.data:
                return []

            return [{"id": m.id, "text": m.text} for m in mentions.data]
        except Exception as e:
            print(f"[Twitter] Failed to fetch mentions: {e}")
            return []

    def reply_to_mention(self, mention_id: str, content: str):
        if not self.client:
            print(f"[Twitter] Mock replying to {mention_id} with: {content}")
            return {"status": "success", "platform": "twitter", "content": content}

        try:
            response = self.client.create_tweet(text=content, in_reply_to_tweet_id=mention_id)
            print(f"[Twitter] Successfully replied to {mention_id}")
            return {"status": "success", "platform": "twitter", "id": response.data['id']}
        except Exception as e:
            print(f"[Twitter] Failed to reply: {e}")
            raise e
