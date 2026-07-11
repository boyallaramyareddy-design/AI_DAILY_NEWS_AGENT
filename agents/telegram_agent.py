"""
telegram_agent.py
--------------------------------------------------------
Telegram Agent
AI Daily News Agent
--------------------------------------------------------
"""

import os
import requests

from config import (
    TELEGRAM_BOT_TOKEN,
    TELEGRAM_CHAT_ID
)

from logger import logger


class TelegramAgent:

    def __init__(self):

        self.token = TELEGRAM_BOT_TOKEN
        self.chat_id = TELEGRAM_CHAT_ID

        self.message_url = (
            f"https://api.telegram.org/bot{self.token}/sendMessage"
        )

        self.document_url = (
            f"https://api.telegram.org/bot{self.token}/sendDocument"
        )

    # --------------------------------------------------

    def _split_message(self, text, limit=4000):
        """
        Split long Telegram messages.
        """
        return [
            text[i:i + limit]
            for i in range(0, len(text), limit)
        ]

    # --------------------------------------------------

    def send_message(self, report):

        try:

            logger.info("Preparing Telegram Message...")

            message = "📰 *AI Daily News Report*\n\n"

            for section in report:

                message += f"📌 *{section['category']}*\n\n"

                message += section["summary"]

                message += "\n\n"

            parts = self._split_message(message)

            for part in parts:

                response = requests.post(

                    self.message_url,

                    data={

                        "chat_id": self.chat_id,

                        "text": part,

                        "parse_mode": "Markdown"

                    },

                    timeout=30

                )

                response.raise_for_status()

            logger.info("Telegram Message Sent.")

            return True

        except Exception as error:

            logger.exception(error)

            return False

    # --------------------------------------------------

    def send_pdf(self, pdf_path):

        if not pdf_path or not os.path.exists(pdf_path):

            logger.warning("PDF not found.")

            return False

        try:

            logger.info("Uploading PDF to Telegram...")

            with open(pdf_path, "rb") as pdf:

                response = requests.post(

                    self.document_url,

                    data={

                        "chat_id": self.chat_id,

                        "caption": "📰 AI Daily News Report"

                    },

                    files={

                        "document": pdf

                    },

                    timeout=60

                )

            response.raise_for_status()

            logger.info("PDF Sent Successfully.")

            return True

        except Exception as error:

            logger.exception(error)

            return False


# ---------------------------------------------------------
# Testing
# ---------------------------------------------------------

if __name__ == "__main__":

    report = [

        {

            "category": "Technology",

            "summary": "• Google introduced a new Gemini update.\n• Microsoft announced new AI features.",

            "articles": []

        },

        {

            "category": "Sports",

            "summary": "• India won the ODI series.\n• IPL schedule announced.",

            "articles": []

        }

    ]

    telegram = TelegramAgent()

    telegram.send_message(report)

    # Uncomment to test PDF upload
    # telegram.send_pdf("reports/Daily_News_Report.pdf")