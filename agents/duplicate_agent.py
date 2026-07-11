"""
duplicate_agent.py
-------------------------------------------------------
Remove Duplicate News Articles
AI Daily News Agent
-------------------------------------------------------
"""

from difflib import SequenceMatcher

from logger import logger


class DuplicateAgent:

    def __init__(self, similarity_threshold=0.90):
        """
        similarity_threshold:
        0.90 = 90% title similarity
        """
        self.similarity_threshold = similarity_threshold

    # --------------------------------------------------

    def _similar(self, text1, text2):

        return SequenceMatcher(
            None,
            text1.lower(),
            text2.lower()
        ).ratio()

    # --------------------------------------------------

    def remove_duplicates(self, articles):

        logger.info("Checking duplicate news...")

        unique_articles = []

        seen_links = set()

        for article in articles:

            title = article.get("title", "").strip()

            link = article.get("link", "").strip()

            # Skip if no title
            if not title:
                continue

            # Exact duplicate by link
            if link and link in seen_links:
                continue

            duplicate = False

            # Check similar titles
            for existing in unique_articles:

                score = self._similar(
                    title,
                    existing["title"]
                )

                if score >= self.similarity_threshold:

                    duplicate = True

                    logger.info(
                        f"Duplicate Removed ({score:.2f}) : {title}"
                    )

                    break

            if not duplicate:

                unique_articles.append(article)

                if link:
                    seen_links.add(link)

        logger.info(
            f"Original Articles : {len(articles)}"
        )

        logger.info(
            f"Unique Articles : {len(unique_articles)}"
        )

        logger.info(
            f"Removed : {len(articles)-len(unique_articles)}"
        )

        return unique_articles


# ----------------------------------------------------------
# Testing
# ----------------------------------------------------------

if __name__ == "__main__":

    sample_news = [

        {
            "title": "Google launches Gemini 3",
            "link": "https://abc.com"
        },

        {
            "title": "Google launches Gemini 3 AI",
            "link": "https://xyz.com"
        },

        {
            "title": "India wins ODI series",
            "link": "https://sports.com"
        },

        {
            "title": "India wins ODI series",
            "link": "https://sports.com"
        }

    ]

    agent = DuplicateAgent()

    unique = agent.remove_duplicates(sample_news)

    print("\n")

    print("=" * 60)

    for article in unique:

        print(article["title"])