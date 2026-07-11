"""
database.py
----------------------------------------
SQLite Database Manager
AI Daily News Agent
----------------------------------------
"""

import sqlite3
from datetime import datetime

from config import DATABASE_PATH


class NewsDatabase:

    def __init__(self):

        self.conn = sqlite3.connect(
            DATABASE_PATH,
            check_same_thread=False
        )

        self.cursor = self.conn.cursor()

        self.create_table()

    # --------------------------------------------------

    def create_table(self):

        self.cursor.execute("""

        CREATE TABLE IF NOT EXISTS news(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            title TEXT NOT NULL,

            link TEXT UNIQUE,

            source TEXT,

            category TEXT,

            published TEXT,

            sent_date TEXT

        )

        """)

        self.conn.commit()

    # --------------------------------------------------

    def news_exists(self, link):

        self.cursor.execute(

            "SELECT id FROM news WHERE link=?",

            (link,)

        )

        return self.cursor.fetchone() is not None

    # --------------------------------------------------

    def save_news(

        self,

        title,

        link,

        source,

        category,

        published

    ):

        if self.news_exists(link):

            return False

        self.cursor.execute("""

        INSERT INTO news(

            title,

            link,

            source,

            category,

            published,

            sent_date

        )

        VALUES(?,?,?,?,?,?)

        """,

        (

            title,

            link,

            source,

            category,

            published,

            datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        )

        )

        self.conn.commit()

        return True

    # --------------------------------------------------

    def get_all_news(self):

        self.cursor.execute("""

        SELECT

            id,

            title,

            source,

            category,

            published,

            sent_date

        FROM news

        ORDER BY id DESC

        """)

        return self.cursor.fetchall()

    # --------------------------------------------------

    def search_news(self, keyword):

        self.cursor.execute("""

        SELECT

            title,

            source,

            category,

            published

        FROM news

        WHERE title LIKE ?

        ORDER BY id DESC

        """,

        (f"%{keyword}%",)

        )

        return self.cursor.fetchall()

    # --------------------------------------------------

    def get_category_count(self):

        self.cursor.execute("""

        SELECT

            category,

            COUNT(*)

        FROM news

        GROUP BY category

        ORDER BY COUNT(*) DESC

        """)

        return self.cursor.fetchall()

    # --------------------------------------------------

    def get_total_news(self):

        self.cursor.execute(

            "SELECT COUNT(*) FROM news"

        )

        return self.cursor.fetchone()[0]

    # --------------------------------------------------

    def delete_old_news(self, days=30):

        self.cursor.execute("""

        DELETE FROM news

        WHERE sent_date < datetime('now', ?)

        """,

        (f"-{days} day",)

        )

        self.conn.commit()

    # --------------------------------------------------

    def close(self):

        self.conn.close()


# ======================================================
# Testing
# ======================================================

if __name__ == "__main__":

    db = NewsDatabase()

    print("=" * 60)
    print("AI NEWS DATABASE")
    print("=" * 60)

    print("\nTotal News:", db.get_total_news())

    print("\nCategory Statistics")

    for category, count in db.get_category_count():

        print(f"{category:25} {count}")

    print("\nRecent Articles")

    for row in db.get_all_news()[:10]:

        print(row)

    db.close()