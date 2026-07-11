"""
config.py
---------------------------------------
AI Daily News Agent Configuration
"""

import os
from dotenv import load_dotenv

# ==========================================
# Load Environment Variables
# ==========================================

load_dotenv()

# ==========================================
# Base Directory
# ==========================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

REPORT_FOLDER = os.path.join(BASE_DIR, "reports")
LOG_FOLDER = os.path.join(BASE_DIR, "logs")
DATABASE_FOLDER = os.path.join(BASE_DIR, "database")

os.makedirs(REPORT_FOLDER, exist_ok=True)
os.makedirs(LOG_FOLDER, exist_ok=True)
os.makedirs(DATABASE_FOLDER, exist_ok=True)

DATABASE_PATH = os.path.join(DATABASE_FOLDER, "news.db")

# ==========================================
# Gemini
# ==========================================

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

MODEL_NAME = "gemini-2.5-flash"

# ==========================================
# Email
# ==========================================

EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")
EMAIL_RECIPIENT = os.getenv("EMAIL_RECIPIENT")

SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587

# ==========================================
# Telegram
# ==========================================

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

# ==========================================
# Scheduler
# ==========================================

SCHEDULE_HOUR = int(os.getenv("SCHEDULE_HOUR", 8))
SCHEDULE_MINUTE = int(os.getenv("SCHEDULE_MINUTE", 0))

# ==========================================
# News Settings
# ==========================================

MAX_NEWS = int(os.getenv("MAX_NEWS", 100))

# ==========================================
# RSS NEWS FEEDS
# ==========================================

NEWS_FEEDS = {

    "Andhra Pradesh": [
        "https://news.google.com/rss/search?q=Andhra+Pradesh&hl=en-IN&gl=IN&ceid=IN:en",
        "https://news.google.com/rss/search?q=Amaravati&hl=en-IN&gl=IN&ceid=IN:en",
        "https://news.google.com/rss/search?q=Visakhapatnam&hl=en-IN&gl=IN&ceid=IN:en",
        "https://news.google.com/rss/search?q=Vijayawada&hl=en-IN&gl=IN&ceid=IN:en",
        "https://news.google.com/rss/search?q=Tirupati&hl=en-IN&gl=IN&ceid=IN:en",
        "https://news.google.com/rss/search?q=Ongole&hl=en-IN&gl=IN&ceid=IN:en",
        "https://news.google.com/rss/search?q=Prakasam&hl=en-IN&gl=IN&ceid=IN:en",
    ],

    "India": [
        "https://news.google.com/rss?hl=en-IN&gl=IN&ceid=IN:en",
        "https://www.thehindu.com/news/national/feeder/default.rss",
    ],

    "World": [
        "https://feeds.bbci.co.uk/news/world/rss.xml",
    ],

    "Technology": [
        "https://feeds.bbci.co.uk/news/technology/rss.xml",
        "https://www.thehindu.com/sci-tech/technology/feeder/default.rss",
        "https://techcrunch.com/feed/",
        "https://www.technologyreview.com/feed/",
    ],

    "Artificial Intelligence": [
        "https://news.google.com/rss/search?q=Artificial+Intelligence&hl=en-IN&gl=IN&ceid=IN:en",
        "https://news.google.com/rss/search?q=Generative+AI&hl=en-IN&gl=IN&ceid=IN:en",
        "https://news.google.com/rss/search?q=OpenAI&hl=en-IN&gl=IN&ceid=IN:en",
        "https://news.google.com/rss/search?q=Gemini+AI&hl=en-IN&gl=IN&ceid=IN:en",
    ],

    "Business": [
        "https://news.google.com/rss/search?q=Business&hl=en-IN&gl=IN&ceid=IN:en",
        "https://news.google.com/rss/search?q=Stock+Market&hl=en-IN&gl=IN&ceid=IN:en",
    ],

    "Education": [
        "https://news.google.com/rss/search?q=Education&hl=en-IN&gl=IN&ceid=IN:en",
        "https://news.google.com/rss/search?q=UPSC&hl=en-IN&gl=IN&ceid=IN:en",
        "https://news.google.com/rss/search?q=APPSC&hl=en-IN&gl=IN&ceid=IN:en",
    ],

    "Health": [
        "https://news.google.com/rss/search?q=Health&hl=en-IN&gl=IN&ceid=IN:en",
        "https://news.google.com/rss/search?q=WHO&hl=en-IN&gl=IN&ceid=IN:en",
    ],

    "Sports": [
        "https://news.google.com/rss/search?q=Sports&hl=en-IN&gl=IN&ceid=IN:en",
        "https://news.google.com/rss/search?q=Cricket&hl=en-IN&gl=IN&ceid=IN:en",
        "https://news.google.com/rss/search?q=IPL&hl=en-IN&gl=IN&ceid=IN:en",
    ],
}

# ==========================================
# Validate Environment Variables
# ==========================================

required = {
    "GEMINI_API_KEY": GEMINI_API_KEY,
    "EMAIL_ADDRESS": EMAIL_ADDRESS,
    "EMAIL_PASSWORD": EMAIL_PASSWORD,
    "EMAIL_RECIPIENT": EMAIL_RECIPIENT,
    "TELEGRAM_BOT_TOKEN": TELEGRAM_BOT_TOKEN,
    "TELEGRAM_CHAT_ID": TELEGRAM_CHAT_ID,
}

missing = [key for key, value in required.items() if not value]

if missing:
    print("\nMissing Environment Variables:")
    for item in missing:
        print(f" - {item}")
else:
    print("Configuration Loaded Successfully.")