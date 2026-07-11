"""
logger.py
---------------------------------------
Central Logging Configuration
AI Daily News Agent
"""

import os
import logging
from logging.handlers import TimedRotatingFileHandler

from config import LOG_FOLDER

# ==========================================
# Create Log Folder
# ==========================================

os.makedirs(LOG_FOLDER, exist_ok=True)

# ==========================================
# Log File
# ==========================================

LOG_FILE = os.path.join(LOG_FOLDER, "app.log")

# ==========================================
# Logger
# ==========================================

logger = logging.getLogger("AI_NEWS_AGENT")

# Prevent duplicate handlers if imported multiple times
if not logger.handlers:

    logger.setLevel(logging.INFO)

    # --------------------------------------
    # Formatter
    # --------------------------------------

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)-8s | %(filename)s | %(message)s",
        "%Y-%m-%d %H:%M:%S"
    )

    # --------------------------------------
    # Console Handler
    # --------------------------------------

    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    # --------------------------------------
    # File Handler
    # Creates a new log file every day
    # Keeps last 30 log files
    # --------------------------------------

    file_handler = TimedRotatingFileHandler(
        LOG_FILE,
        when="midnight",
        interval=1,
        backupCount=30,
        encoding="utf-8"
    )

    file_handler.setFormatter(formatter)

    # --------------------------------------
    # Add Handlers
    # --------------------------------------

    logger.addHandler(console_handler)
    logger.addHandler(file_handler)

# ==========================================
# Test
# ==========================================

if __name__ == "__main__":

    logger.info("Application Started")
    logger.info("Fetching Latest News")
    logger.warning("RSS Feed is Slow")
    logger.error("Email Sending Failed")
    logger.info("Application Finished")