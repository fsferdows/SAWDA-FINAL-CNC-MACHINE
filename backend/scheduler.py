from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.interval import IntervalTrigger
from datetime import datetime
from backend.database import SessionLocal
from backend.models import Post
from backend.platforms.twitter import TwitterClient
from backend.platforms.facebook import FacebookClient
from backend.platforms.instagram import InstagramClient
from backend.platforms.linkedin import LinkedInClient
from backend.platforms.youtube import YouTubeClient
from backend.ai_module import AIManager

scheduler = BackgroundScheduler()

twitter = TwitterClient()
facebook = FacebookClient()
instagram = InstagramClient()
linkedin = LinkedInClient()
youtube = YouTubeClient()
ai_manager = AIManager()

def publish_scheduled_posts():
    print(f"[{datetime.utcnow()}] Checking for scheduled posts...")
    db = SessionLocal()
    try:
        # Find posts that are scheduled for now or in the past, and are still pending
        posts = db.query(Post).filter(
            Post.status == "pending",
            Post.scheduled_time <= datetime.utcnow()
        ).all()

        for post in posts:
            print(f"Publishing post ID {post.id} to {post.platform}")
            try:
                if post.platform == "twitter":
                    twitter.post_tweet(post.content)
                elif post.platform == "facebook":
                    facebook.post_to_page(post.content)
                elif post.platform == "linkedin":
                    linkedin.post_update(post.content)
                elif post.platform == "instagram":
                    # Assume we have some placeholder image for now or content
                    # Note: You can upgrade this to pull an image based on AI later
                    instagram.post_photo("https://example.com/placeholder.jpg", post.content)
                elif post.platform == "youtube":
                    # Same here, placeholder for a YouTube video title and description
                    youtube.post_video("/path/to/mock_video.mp4", post.content[:50], post.content)

                post.status = "posted"
            except Exception as e:
                print(f"Failed to publish post ID {post.id}: {e}")
                post.status = "failed"

            db.commit()

    finally:
        db.close()

def poll_and_reply_to_comments():
    print(f"[{datetime.utcnow()}] Polling for new comments to reply to...")

    # Check Twitter mentions
    try:
        mentions = twitter.get_mentions()
        for mention in mentions:
            reply_text = ai_manager.generate_reply(mention['text'], "twitter")
            twitter.reply_to_mention(mention['id'], reply_text)
    except Exception as e:
        print(f"Error checking Twitter mentions: {e}")

    # Check Facebook comments (requires page_id/post_id configuration in reality)
    try:
        comments = facebook.get_comments()
        for comment in comments:
            reply_text = ai_manager.generate_reply(comment['message'], "facebook")
            facebook.reply_to_comment(comment['id'], reply_text)
    except Exception as e:
         print(f"Error checking Facebook comments: {e}")

def start_scheduler():
    # Schedule post publishing every minute
    scheduler.add_job(
        publish_scheduled_posts,
        trigger=IntervalTrigger(minutes=1),
        id="publish_posts",
        name="Publish scheduled posts",
        replace_existing=True,
    )

    # Schedule comment polling every 5 minutes
    scheduler.add_job(
        poll_and_reply_to_comments,
        trigger=IntervalTrigger(minutes=5),
        id="poll_comments",
        name="Poll and reply to comments",
        replace_existing=True,
    )

    scheduler.start()
    print("Background task scheduler started.")

def stop_scheduler():
    scheduler.shutdown()
