"""
news_agent.py
---------------------------------------------
Fetch Latest News from RSS Feeds
Supports Category-wise RSS
---------------------------------------------
"""

import feedparser
from tenacity import retry, stop_after_attempt, wait_fixed

from config import NEWS_FEEDS, MAX_NEWS
from database import NewsDatabase
from logger import logger


class NewsAgent:

    def __init__(self):

        self.db = NewsDatabase()

    # -----------------------------------------------------

    @retry(
        stop=stop_after_attempt(3),
        wait=wait_fixed(2)
    )
    def fetch_news(self):

        logger.info("Fetching latest news...")

        all_news = []

        seen_links = set()

        # Loop through categories
        for category, feeds in NEWS_FEEDS.items():

            logger.info(f"Category : {category}")

            for feed_url in feeds:

                logger.info(f"Reading : {feed_url}")

                try:

                    feed = feedparser.parse(feed_url)

                    if feed.bozo:
                        logger.warning(f"Invalid Feed : {feed_url}")
                        continue

                    source = feed.feed.get(
                        "title",
                        "Unknown"
                    )

                    for article in feed.entries:

                        link = article.get("link", "")

                        if not link:
                            continue

                        # Duplicate in current run
                        if link in seen_links:
                            continue

                        # Already stored in SQLite
                        if self.db.news_exists(link):
                            continue

                        seen_links.add(link)

                        news = {

                            "title": article.get(
                                "title",
                                "No Title"
                            ),

                            "summary": article.get(
                                "summary",
                                ""
                            ),

                            "published": article.get(
                                "published",
                                ""
                            ),

                            "link": link,

                            "source": source,

                            "category": category

                        }

                        all_news.append(news)

                        if len(all_news) >= MAX_NEWS:

                            logger.info(
                                f"Collected {MAX_NEWS} articles."
                            )

                            return all_news

                except Exception as error:

                    logger.exception(error)

        logger.info(
            f"Total Articles : {len(all_news)}"
        )

        return all_news

    # -----------------------------------------------------

    def save_sent_news(self, news_list):

        logger.info("Saving news into SQLite...")

        count = 0

        for article in news_list:

            saved = self.db.save_news(

                title=article["title"],

                link=article["link"],

                source=article["source"],

                category=article["category"],

                published=article["published"]

            )

            if saved:
                count += 1

        logger.info(f"{count} articles saved.")

    # -----------------------------------------------------

    def close(self):

        self.db.close()


# ==========================================================
# Test
# ==========================================================

if __name__ == "__main__":

    agent = NewsAgent()

    news = agent.fetch_news()

    print("\n")
    print("=" * 80)
    print("LATEST NEWS")
    print("=" * 80)

    for i, article in enumerate(news, start=1):

        print(f"\n{i}")

        print(f"Category  : {article['category']}")
        print(f"Source    : {article['source']}")
        print(f"Title     : {article['title']}")
        print(f"Published : {article['published']}")
        print(f"Link      : {article['link']}")

    agent.save_sent_news(news)

    print("\nTotal:", len(news))

    agent.close()