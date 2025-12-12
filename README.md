# Reddit to Social Media Automation

An automated bot that fetches trending posts from Reddit, generates summaries using Google Gemini AI, posts to LinkedIn, and sends email newsletters.

## Features
- **Reddit Scanning**: Fetches top posts from configured subreddits.
- **AI Content Generation**: Uses Google Gemini to create engaging LinkedIn posts and detailed newsletters.
- **LinkedIn Integration**: Automatically posts summaries to your LinkedIn profile.
- **Email Newsletter**: Sends weekly/daily digests to subscribers via SMTP.
- **Web Dashboard**: React-based frontend to manage subreddits, subscribers, and trigger workflows.

## Prerequisites
- Python 3.9+
- Node.js & npm
- API Keys/Credentials for:
    - Reddit (Client ID, Secret)
    - LinkedIn (Client ID, Secret, Access Token)
    - Google Gemini (API Key)
    - Gmail/SMTP (App Password)

## Setup

### 1. Clone & Install Backend
```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Configure Environment
Create a `.env` file in the root directory:
```ini
# Reddit API
REDDIT_CLIENT_ID="your_reddit_id"
REDDIT_CLIENT_SECRET="your_reddit_secret"
REDDIT_USER_AGENT="Python:NewsletterBot:v1.0"

# LinkedIn API
LINKEDIN_CLIENT_ID="your_linkedin_id"
LINKEDIN_CLIENT_SECRET="your_linkedin_secret"
LINKEDIN_ACCESS_TOKEN="your_access_token"
LINKEDIN_URN="urn:li:person:your_id"

# Google Gemini API
GEMINI_API_KEY="your_gemini_key"

# Email (SMTP)
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
SMTP_USERNAME=your_email@gmail.com
SMTP_PASSWORD=your_app_password
EMAIL_FROM=your_email@gmail.com

# Database
DATABASE_URL=sqlite:///./reddit_social.db
```

### 3. Initialize Database
```bash
python seed_data.py
```

### 4. Install Frontend
```bash
cd frontend
npm install
```

## Running the Application

### Start Backend
In the root directory:
```bash
uvicorn app.main:app --reload
```

### Start Frontend
In a new terminal, inside `frontend/`:
```bash
npm run dev
```
Open [http://localhost:5173](http://localhost:5173) to view the dashboard.

## Usage
1.  **Add Subreddits**: Use the dashboard to add subreddits you want to track.
2.  **Add Subscribers**: Add email addresses to receive the newsletter.
3.  **Run Workflow**: Click "Run Workflow Now" on the dashboard to trigger the fetch-generate-publish cycle.
