"""
summarizer_agent.py
----------------------------------------------------
AI News Summarizer using Google Gemini
----------------------------------------------------
"""

from google import genai

from config import GEMINI_API_KEY, MODEL_NAME
from logger import logger


class SummarizerAgent:

    def __init__(self):

        self.client = genai.Client(
            api_key=GEMINI_API_KEY
        )

    # -------------------------------------------------

    def summarize(self, categorized_news):

        logger.info("Generating AI Summary...")

        final_report = []

        for category, articles in categorized_news.items():

            logger.info(f"Summarizing : {category}")

            article_text = ""

            for i, article in enumerate(articles, start=1):

                article_text += f"""
Article {i}

Title:
{article['title']}

Source:
{article['source']}

Published:
{article['published']}

Summary:
{article.get('summary', '')}

Link:
{article['link']}

-----------------------------------------

"""

            prompt = f"""
You are a professional News Editor.

Category:
{category}

Below are today's news articles.

Tasks:

1. Read all articles.

2. Remove duplicate information.

3. Write a professional summary.

4. Mention major developments.

5. Keep important facts.

6. Use simple English.

7. Do not invent information.

8. Give bullet points.

9. Maximum 300 words.

Articles

{article_text}
"""

            try:

                response = self.client.models.generate_content(

                    model=MODEL_NAME,

                    contents=prompt

                )

                summary = response.text

            except Exception as error:

                logger.exception(error)

                summary = "Summary generation failed."

            final_report.append({

                "category": category,

                "summary": summary,

                "articles": articles

            })

        logger.info("AI Summary Completed.")

        return final_report


# -------------------------------------------------------
# Testing
# -------------------------------------------------------

if __name__ == "__main__":

    sample = {

        "Technology": [

            {

                "title": "Google launches Gemini",

                "source": "BBC",

                "published": "Today",

                "summary": "New AI model released",

                "link": "https://example.com"

            }

        ]

    }

    agent = SummarizerAgent()

    report = agent.summarize(sample)

    print()

    print("=" * 70)

    for item in report:

        print(item["category"])

        print("-" * 70)

        print(item["summary"])

        print()