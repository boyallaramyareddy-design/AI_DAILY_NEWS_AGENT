"""
app.py
----------------------------------------------------------
AI Daily News Agent
Industry Level Version
----------------------------------------------------------
"""

from datetime import datetime

from logger import logger

from config import (
    EMAIL_RECIPIENT
)

from agents.news_agent import NewsAgent
from agents.duplicate_agent import DuplicateAgent
from agents.categorizer_agent import CategorizerAgent
from agents.summarizer_agent import SummarizerAgent
from agents.report_agent import ReportAgent
from agents.email_agent import EmailAgent
from agents.telegram_agent import TelegramAgent
from agents.scheduler_agent import SchedulerAgent


# =========================================================
# Main Workflow
# =========================================================

def run_news_agent():

    logger.info("=" * 70)
    logger.info("AI DAILY NEWS AGENT STARTED")
    logger.info("=" * 70)

    # ------------------------------------------
    # Initialize Agents
    # ------------------------------------------

    news_agent = NewsAgent()

    duplicate_agent = DuplicateAgent()

    categorizer = CategorizerAgent()

    summarizer = SummarizerAgent()

    reporter = ReportAgent()

    email = EmailAgent()

    telegram = TelegramAgent()

    try:

        # ------------------------------------------
        # Fetch News
        # ------------------------------------------

        logger.info("Fetching Latest News...")

        news = news_agent.fetch_news()

        if not news:

            logger.warning("No News Found.")

            return

        logger.info(f"Fetched {len(news)} Articles")

        # ------------------------------------------
        # Remove Duplicates
        # ------------------------------------------

        news = duplicate_agent.remove_duplicates(news)

        logger.info(f"After Duplicate Removal : {len(news)}")

        # ------------------------------------------
        # Categorize
        # ------------------------------------------

        categorized_news = categorizer.categorize(news)

        logger.info(
            f"Categories : {len(categorized_news)}"
        )

        # ------------------------------------------
        # Gemini Summary
        # ------------------------------------------

        report = summarizer.summarize(categorized_news)

        # ------------------------------------------
        # Generate PDF
        # ------------------------------------------

        pdf_file = reporter.generate_pdf(report)

        logger.info(pdf_file)

        # ------------------------------------------
        # Email
        # ------------------------------------------

        logger.info("Sending Email...")

        email.send_email(

            receiver_email=EMAIL_RECIPIENT,

            subject=f"📰 AI Daily News Report - {datetime.now().strftime('%d %B %Y')}",

            report=report,

            attachment_path=pdf_file

        )

        # ------------------------------------------
        # Telegram
        # ------------------------------------------

        logger.info("Sending Telegram Message...")

        telegram.send_message(report)

        logger.info("Sending Telegram PDF...")

        telegram.send_pdf(pdf_file)

        # ------------------------------------------
        # Save News
        # ------------------------------------------

        news_agent.save_sent_news(news)

        logger.info("Database Updated.")

        logger.info("=" * 70)

        logger.info("WORKFLOW COMPLETED SUCCESSFULLY")

        logger.info("=" * 70)

    except Exception as error:

        logger.exception(error)

    finally:

        news_agent.close()


# =========================================================
# Main
# =========================================================

if __name__ == "__main__":

    scheduler = SchedulerAgent(run_news_agent)

    # ----------------------------------------
    # Run immediately
    # ----------------------------------------

    scheduler.run_immediately()

    # ----------------------------------------
    # Daily Schedule
    # Reads time from .env
    # ----------------------------------------

    scheduler.run_daily()

    # ----------------------------------------
    # Uncomment for testing every minute
    # scheduler.run_every_minutes(1)
    # ----------------------------------------

    scheduler.start()