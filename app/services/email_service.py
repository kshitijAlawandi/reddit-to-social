import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os
from dotenv import load_dotenv

load_dotenv()

class EmailService:
    def __init__(self):
        self.smtp_server = os.getenv("SMTP_SERVER", "smtp.gmail.com")
        self.smtp_port = int(os.getenv("SMTP_PORT", 587))
        self.username = os.getenv("SMTP_USERNAME")
        self.password = os.getenv("SMTP_PASSWORD")
        self.from_email = os.getenv("EMAIL_FROM")
        
        if not self.username or not self.password:
            print("Warning: Email credentials not found.")
            self.enabled = False
        else:
            self.enabled = True

    def send_newsletter(self, subscribers: list, subject: str, content: str):
        if not self.enabled:
            return False

        success_count = 0
        
        # Connect once (optimization: could be per email if list is huge, but for now this is fine)
        try:
            server = smtplib.SMTP(self.smtp_server, self.smtp_port)
            server.starttls()
            server.login(self.username, self.password)
        except Exception as e:
            print(f"Error connecting to SMTP server: {e}")
            return False

        for email in subscribers:
            try:
                msg = MIMEMultipart()
                msg['From'] = self.from_email
                msg['To'] = email
                msg['Subject'] = subject

                msg.attach(MIMEText(content, 'plain')) # Could be HTML later

                server.send_message(msg)
                success_count += 1
            except Exception as e:
                print(f"Error sending email to {email}: {e}")

        server.quit()
        print(f"Sent newsletter to {success_count} subscribers.")
        return success_count

email_service = EmailService()
