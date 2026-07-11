"""
report_agent.py
-------------------------------------------------------
Generate Professional PDF Report
AI Daily News Agent
-------------------------------------------------------
"""

import os
from datetime import datetime

from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.enums import TA_CENTER
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    PageBreak
)

from config import REPORT_FOLDER
from logger import logger


class ReportAgent:

    def __init__(self):

        self.styles = getSampleStyleSheet()

        self.title_style = self.styles["Heading1"]
        self.title_style.alignment = TA_CENTER

        self.heading_style = self.styles["Heading2"]

        self.normal_style = self.styles["BodyText"]

    # --------------------------------------------------

    def generate_pdf(self, report):

        logger.info("Generating PDF Report...")

        filename = f"Daily_News_Report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"

        pdf_path = os.path.join(

            REPORT_FOLDER,

            filename

        )

        doc = SimpleDocTemplate(pdf_path)

        story = []

        # --------------------------------------------------
        # Cover Page
        # --------------------------------------------------

        story.append(

            Paragraph(

                "AI DAILY NEWS REPORT",

                self.title_style

            )

        )

        story.append(Spacer(1, 20))

        story.append(

            Paragraph(

                datetime.now().strftime("%d %B %Y"),

                self.heading_style

            )

        )

        story.append(Spacer(1, 25))

        story.append(

            Paragraph(

                "Automatically generated using Gemini AI",

                self.normal_style

            )

        )

        story.append(PageBreak())

        # --------------------------------------------------
        # Category Sections
        # --------------------------------------------------

        for section in report:

            category = section["category"]

            summary = section["summary"]

            articles = section["articles"]

            story.append(

                Paragraph(

                    category,

                    self.heading_style

                )

            )

            story.append(Spacer(1, 10))

            story.append(

                Paragraph(

                    "<b>AI Summary</b>",

                    self.normal_style

                )

            )

            story.append(

                Paragraph(

                    summary.replace("\n", "<br/>"),

                    self.normal_style

                )

            )

            story.append(Spacer(1, 12))

            story.append(

                Paragraph(

                    "<b>Articles</b>",

                    self.normal_style

                )

            )

            story.append(Spacer(1, 8))

            for index, article in enumerate(

                articles,

                start=1

            ):

                article_text = f"""

<b>{index}. {article['title']}</b><br/>

Source : {article['source']}<br/>

Published : {article['published']}<br/>

Category : {article['category']}<br/>

Link : {article['link']}

"""

                story.append(

                    Paragraph(

                        article_text,

                        self.normal_style

                    )

                )

                story.append(Spacer(1, 10))

            story.append(PageBreak())

        # --------------------------------------------------

        doc.build(

            story,

            onFirstPage=self.add_page_number,

            onLaterPages=self.add_page_number

        )

        logger.info(f"PDF Saved : {pdf_path}")

        return pdf_path

    # --------------------------------------------------

    def add_page_number(

        self,

        canvas,

        doc

    ):

        page = canvas.getPageNumber()

        canvas.setFont(

            "Helvetica",

            9

        )

        canvas.drawRightString(

            560,

            20,

            f"Page {page}"

        )


# ------------------------------------------------------
# Testing
# ------------------------------------------------------

if __name__ == "__main__":

    sample_report = [

        {

            "category": "Technology",

            "summary": """

• Google introduced a new AI feature.

• Microsoft announced security updates.

""",

            "articles": [

                {

                    "title": "Google launches Gemini update",

                    "source": "BBC",

                    "published": "Today",

                    "category": "Technology",

                    "link": "https://example.com"

                },

                {

                    "title": "Microsoft AI expansion",

                    "source": "TechCrunch",

                    "published": "Today",

                    "category": "Technology",

                    "link": "https://example.com"

                }

            ]

        }

    ]

    report = ReportAgent()

    pdf = report.generate_pdf(sample_report)

    print()

    print("PDF Generated Successfully")

    print(pdf)