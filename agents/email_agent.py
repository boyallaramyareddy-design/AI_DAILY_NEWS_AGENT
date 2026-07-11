"""
email_agent.py
-------------------------------------------------------
Email Agent
AI Daily News Agent
-------------------------------------------------------
"""

import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders

from config import (
    EMAIL_ADDRESS,
    EMAIL_PASSWORD,
    SMTP_SERVER,
    SMTP_PORT,
)

from logger import logger


class EmailAgent:

    def __init__(self):

        self.sender = EMAIL_ADDRESS
        self.password = EMAIL_PASSWORD

    # --------------------------------------------------

    def send_email(

        self,

        receiver_email,

        subject,

        report,

        attachment_path=None

    ):

        try:

            logger.info("Preparing Email...")

            message = MIMEMultipart()

            message["From"] = self.sender
            message["To"] = receiver_email
            message["Subject"] = subject

            # ----------------------------------------------
            # HTML BODY
            # ----------------------------------------------

            html = f"""
            <html>

            <body>

            <h2>📰 AI Daily News Report</h2>

            <p>
            Hello,
            </p>

            <p>
            Please find today's AI-generated news summary below.
            </p>

            <hr>
            """

            for section in report:

                html += f"""

                <h3>{section['category']}</h3>

                <p>{section['summary'].replace(chr(10),'<br>')}</p>

                <ul>

                """

                for article in section["articles"]:

                    html += f"""

                    <li>

                    <b>{article['title']}</b><br>

                    Source : {article['source']}<br>

                    Published : {article['published']}<br>

                    <a href="{article['link']}">
                    Read Article
                    </a>

                    </li>

                    <br>

                    """

                html += "</ul><hr>"

            html += """

            <p>

            Regards,<br>

            AI Daily News Agent

            </p>

            </body>

            </html>

            """

            message.attach(

                MIMEText(

                    html,

                    "html"

                )

            )

            # ----------------------------------------------
            # PDF Attachment
            # ----------------------------------------------

            if attachment_path and os.path.exists(attachment_path):

                with open(

                    attachment_path,

                    "rb"

                ) as file:

                    part = MIMEBase(

                        "application",

                        "octet-stream"

                    )

                    part.set_payload(

                        file.read()

                    )

                encoders.encode_base64(part)

                part.add_header(

                    "Content-Disposition",

                    f'attachment; filename="{os.path.basename(attachment_path)}"'

                )

                message.attach(part)

                logger.info("PDF Attached.")

            # ----------------------------------------------
            # SMTP
            # ----------------------------------------------

            server = smtplib.SMTP(

                SMTP_SERVER,

                SMTP_PORT

            )

            server.starttls()

            server.login(

                self.sender,

                self.password

            )

            server.sendmail(

                self.sender,

                receiver_email,

                message.as_string()

            )

            server.quit()

            logger.info("Email Sent Successfully.")

            return True

        except Exception as error:

            logger.exception(error)

            return False


# ---------------------------------------------------------
# Testing
# ---------------------------------------------------------

if __name__ == "__main__":

    from config import EMAIL_RECIPIENT

    report = [

        {

            "category": "Technology",

            "summary": "Google announced a new Gemini AI update.",

            "articles": [

                {

                    "title": "Google launches Gemini",

                    "source": "BBC",

                    "published": "Today",

                    "link": "https://example.com"

                }

            ]

        }

    ]

    email = EmailAgent()

    success = email.send_email(

        receiver_email=EMAIL_RECIPIENT,

        subject="📰 AI Daily News Report",

        report=report,

        attachment_path=None

    )

    if success:

        print("Email Sent Successfully")

    else:

        print("Email Failed")