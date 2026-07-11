from agents.news_agent import NewsAgent

def run_news_agent():

    news = NewsAgent()

    articles = news.fetch_news()

    print(len(articles))