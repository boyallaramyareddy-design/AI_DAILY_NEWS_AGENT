# 🤖 AI Daily News Agent

An AI-powered automation system that fetches the latest technology and AI news from multiple trusted sources, summarizes it using Google's Gemini model, generates a PDF report, and automatically sends it via Email and Telegram.

---

# Features

* 📰 Fetches the latest news from:

  * Google News
  * The Hindu
  * BBC News
  * TechCrunch
  * MIT Technology Review
* 🤖 AI-powered news summarization using Gemini
* 📄 Generates a professional PDF report
* 📧 Sends the report via Email
* 📱 Sends the summary and PDF via Telegram
* 🗄️ Stores processed news in SQLite to avoid duplicates
* 📝 Logs all application activity
* 🔁 Automatic retry for network failures
* ⚙️ Environment variable support using `.env`
* 🚀 Ready for deployment with Docker, Railway, or Render

---

# Tech Stack

* Python 3.11+
* Google Gemini API
* Feedparser
* SQLite
* ReportLab
* APScheduler
* Python Telegram Bot
* SMTP (Gmail)
* Tenacity
* Python Dotenv

---

# Project Structure

```
AI_Daily_News_Agent/
│
├── app.py
├── config.py
├── logger.py
├── database.py
├── requirements.txt
├── README.md
├── Dockerfile
├── .env
│
├── agents/
│   ├── news_agent.py
│   ├── summarizer_agent.py
│   ├── report_agent.py
│   ├── email_agent.py
│   ├── telegram_agent.py
│   └── scheduler_agent.py
│
├── database/
│   └── news.db
│
├── logs/
│   └── app.log
│
└── reports/
```

---

# Installation

## Clone the Repository

```bash
git clone https://github.com/your-username/AI_Daily_News_Agent.git

cd AI_Daily_News_Agent
```

---

## Create Virtual Environment

### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv

source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Environment Variables

Create a `.env` file in the project root.

```env
GEMINI_API_KEY=YOUR_GEMINI_API_KEY

EMAIL_ADDRESS=your_email@gmail.com
EMAIL_PASSWORD=YOUR_GOOGLE_APP_PASSWORD
EMAIL_RECIPIENT=recipient@gmail.com

TELEGRAM_BOT_TOKEN=YOUR_TELEGRAM_BOT_TOKEN
TELEGRAM_CHAT_ID=YOUR_CHAT_ID

MAX_NEWS=20

SCHEDULE_HOUR=8
SCHEDULE_MINUTE=0

LOG_LEVEL=INFO
```

---

# Running the Application

Run immediately:

```bash
python app.py
```

Run with scheduler (if enabled):

```bash
python app.py
```

---

# Workflow

```
Fetch News
      │
      ▼
Remove Duplicate Articles
      │
      ▼
AI Summarization
      │
      ▼
Generate PDF Report
      │
      ▼
Send Email
      │
      ▼
Send Telegram Message
      │
      ▼
Store News in SQLite
```

---

# News Sources

* Google News
* The Hindu
* BBC News
* TechCrunch
* MIT Technology Review

---

# Logging

Logs are stored in:

```
logs/app.log
```

Example:

```
2026-07-10 08:00:00 | INFO | Fetching latest news
2026-07-10 08:00:05 | INFO | Summary generated
2026-07-10 08:00:10 | INFO | Email sent
2026-07-10 08:00:12 | INFO | Telegram sent
```

---

# Database

SQLite database location:

```
database/news.db
```

Used for:

* Preventing duplicate news notifications
* Tracking processed articles
* Storing article metadata

---

# Deployment

Supported platforms:

* Docker
* Railway
* Render
* AWS EC2
* DigitalOcean
* Azure Virtual Machine

---

# Future Enhancements

* WhatsApp Cloud API integration
* Slack notifications
* Microsoft Teams integration
* Streamlit dashboard
* FastAPI REST API
* PostgreSQL support
* Redis caching
* Multi-language summaries
* AI-powered article categorization
* Sentiment analysis
* Keyword-based filtering
* Docker Compose
* GitHub Actions CI/CD

---

# Author

**Lakshman Ulli**

* AI Engineer | Python Developer | Data Science Enthusiast

---

# License

This project is licensed under the MIT License.

---

# Acknowledgements

* Google Gemini API
* Google News RSS
* BBC News
* The Hindu
* TechCrunch
* MIT Technology Review
* Python Open Source Community
