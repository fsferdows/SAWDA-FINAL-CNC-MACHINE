# Automated Social Media Manager

This is the backend engine for a fully automated social media management system. It uses an AI module (via OpenAI) to generate posts and smart replies, and relies on an internal background task scheduler to publish updates to configured platforms on a schedule and poll for comments.

## Setup Instructions

1. **Prerequisites**: Python 3.10+
2. **Setup Environment**:
   ```bash
   cd backend
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```
3. **Configure API Keys**:
   Set the following environment variables (or create a `.env` file and use a tool like python-dotenv):
   - `OPENAI_API_KEY`: Your OpenAI API key for content generation.
   - `TWITTER_API_KEY`, `TWITTER_API_SECRET`, `TWITTER_ACCESS_TOKEN`, `TWITTER_ACCESS_SECRET`, `TWITTER_BEARER_TOKEN`: For Twitter/X integration.
   - `FACEBOOK_ACCESS_TOKEN`, `FACEBOOK_PAGE_ID`: For Facebook page integration.
   - `INSTAGRAM_ACCESS_TOKEN`, `INSTAGRAM_ACCOUNT_ID`: For Instagram integration.
   - `LINKEDIN_ACCESS_TOKEN`, `LINKEDIN_PERSON_URN`: For LinkedIn integration.
   - `YOUTUBE_CLIENT_SECRETS_FILE`: Path to your YouTube API credentials.

   *(Note: Any platform without credentials configured will run in a mock mode, printing intended actions to the console.)*

4. **Run the Application**:
   From the repository root (or inside the backend folder by adjusting PYTHONPATH):
   ```bash
   export PYTHONPATH=.
   python3 backend/main.py
   ```
   This will automatically initialize the local SQLite database (`social_media_manager.db`), start the FastAPI server on port 8000, and launch the background task scheduler.

## Endpoints

- `GET /`: Health check.
- `GET /api/posts`: List all scheduled and published posts.
- `POST /api/generate-and-schedule`: Provide a topic, platform, and scheduled_time to have AI generate a post and queue it for publishing.
