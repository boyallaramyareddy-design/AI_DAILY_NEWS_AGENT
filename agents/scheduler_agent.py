"""
scheduler_agent.py
-------------------------------------------------------
Scheduler Agent
AI Daily News Agent
-------------------------------------------------------
"""

import time
import schedule

from config import (
    SCHEDULE_HOUR,
    SCHEDULE_MINUTE
)

from logger import logger


class SchedulerAgent:

    def __init__(self, job_function):

        self.job_function = job_function

    # --------------------------------------------------

    def run_daily(self):

        schedule_time = f"{SCHEDULE_HOUR:02d}:{SCHEDULE_MINUTE:02d}"

        schedule.every().day.at(schedule_time).do(
            self.safe_run
        )

        logger.info(
            f"Daily schedule created : {schedule_time}"
        )

    # --------------------------------------------------

    def run_every_minutes(self, minutes=30):

        schedule.every(minutes).minutes.do(
            self.safe_run
        )

        logger.info(
            f"Schedule created : Every {minutes} minute(s)"
        )

    # --------------------------------------------------

    def run_every_hours(self, hours=1):

        schedule.every(hours).hours.do(
            self.safe_run
        )

        logger.info(
            f"Schedule created : Every {hours} hour(s)"
        )

    # --------------------------------------------------

    def run_immediately(self):

        logger.info(
            "Running job immediately..."
        )

        self.safe_run()

    # --------------------------------------------------

    def safe_run(self):

        try:

            logger.info(
                "=" * 60
            )

            logger.info(
                "Starting AI Daily News Workflow"
            )

            self.job_function()

            logger.info(
                "Workflow Completed Successfully"
            )

            logger.info(
                "=" * 60
            )

        except Exception as error:

            logger.exception(error)

    # --------------------------------------------------

    def start(self):

        logger.info(
            "Scheduler Started..."
        )

        while True:

            schedule.run_pending()

            time.sleep(1)


# ----------------------------------------------------------
# Example
# ----------------------------------------------------------

if __name__ == "__main__":

    def sample_job():

        print("Fetching Latest News...")

    scheduler = SchedulerAgent(sample_job)

    # Choose ONE option

    # 1. Run every day at SCHEDULE_HOUR:SCHEDULE_MINUTE
    scheduler.run_daily()

    # 2. Uncomment for testing every minute
    # scheduler.run_every_minutes(1)

    # 3. Uncomment for testing every hour
    # scheduler.run_every_hours(1)

    # 4. Uncomment to execute immediately once
    # scheduler.run_immediately()

    scheduler.start()