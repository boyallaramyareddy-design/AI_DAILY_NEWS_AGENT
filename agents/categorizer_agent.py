"""
categorizer_agent.py
----------------------------------------------------
Industry Level News Categorizer
----------------------------------------------------
"""

from logger import logger


class CategorizerAgent:

    def __init__(self):

        self.categories = {

            "Artificial Intelligence": [

                "ai",
                "artificial intelligence",
                "machine learning",
                "deep learning",
                "llm",
                "chatgpt",
                "gemini",
                "claude",
                "openai",
                "anthropic",
                "copilot",
                "nvidia"

            ],

            "Technology": [

                "technology",
                "tech",
                "google",
                "apple",
                "microsoft",
                "amazon",
                "meta",
                "android",
                "iphone",
                "windows",
                "linux",
                "software",
                "hardware",
                "cybersecurity"

            ],

            "Business": [

                "business",
                "economy",
                "stock",
                "market",
                "share",
                "finance",
                "startup",
                "ipo",
                "investment",
                "bank",
                "rbi"

            ],

            "Sports": [

                "cricket",
                "ipl",
                "football",
                "fifa",
                "tennis",
                "olympics",
                "kabaddi",
                "badminton"

            ],

            "Health": [

                "health",
                "hospital",
                "medical",
                "medicine",
                "covid",
                "virus",
                "vaccine",
                "who"

            ],

            "Education": [

                "education",
                "student",
                "college",
                "school",
                "exam",
                "upsc",
                "appsc",
                "iit",
                "jee",
                "neet"

            ],

            "Andhra Pradesh": [

                "andhra",
                "amaravati",
                "vijayawada",
                "visakhapatnam",
                "vizag",
                "tirupati",
                "ongole",
                "prakasam",
                "guntur",
                "kadapa"

            ],

            "India": [

                "india",
                "delhi",
                "parliament",
                "modi",
                "supreme court",
                "lok sabha",
                "rajya sabha"

            ],

            "World": [

                "usa",
                "america",
                "china",
                "russia",
                "uk",
                "europe",
                "israel",
                "iran",
                "pakistan",
                "united nations"

            ]

        }

    # -----------------------------------------------------

    def categorize(self, articles):

        logger.info("Categorizing Articles...")

        categorized = {}

        for article in articles:

            text = (

                article["title"] +

                " " +

                article.get("summary", "")

            ).lower()

            assigned = article.get(
                "category",
                "General"
            )

            for category, keywords in self.categories.items():

                if any(keyword in text for keyword in keywords):

                    assigned = category

                    break

            article["category"] = assigned

            categorized.setdefault(
                assigned,
                []
            ).append(article)

        logger.info(
            f"Created {len(categorized)} categories."
        )

        return categorized


# ----------------------------------------------------------
# Testing
# ----------------------------------------------------------

if __name__ == "__main__":

    sample_news = [

        {
            "title": "Google launches Gemini 3",
            "summary": "AI model released",
            "category": "Technology"
        },

        {
            "title": "India wins ODI Series",
            "summary": "Cricket news",
            "category": "Sports"
        },

        {
            "title": "AP Government launches scheme",
            "summary": "Amaravati announcement",
            "category": "India"
        }

    ]

    agent = CategorizerAgent()

    data = agent.categorize(sample_news)

    print()

    for category, articles in data.items():

        print("=" * 60)

        print(category)

        print("=" * 60)

        for item in articles:

            print(item["title"])