from dotenv import load_dotenv
import os

# Always load .env from the same directory as this file
load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), '.env'))

import imaplib
import email
import re
import random

class OtpLibrary:
    @staticmethod
    def random_otp():
        """Generate a random 6-digit OTP."""
        return str(random.randint(100000, 999999))

    def get_email(self):
        """Return EMAIL from .env file only."""
        return os.getenv("EMAIL")

    def get_password(self):
        """Return PASSWORD from .env file only."""
        return os.getenv("PASSWORD")

    def fetch_otp(self, email_address, password, mailboxes=['INBOX']):
        """Fetch the latest 6-digit OTP from email."""
        otp = None
        mail = imaplib.IMAP4_SSL("imap.gmail.com")
        mail.login(email_address, password)

        try:
            for mailbox in mailboxes:
                try:
                    mail.select(mailbox)
                    result, data = mail.search(None, "ALL")
                    mail_ids = data[0].split()[-5:]  # Check last 5 emails

                    for mail_id in reversed(mail_ids):
                        result, msg_data = mail.fetch(mail_id, "(RFC822)")
                        for response_part in msg_data:
                            if isinstance(response_part, tuple):
                                msg = email.message_from_bytes(response_part[1])
                                body = ""

                                if msg.is_multipart():
                                    for part in msg.walk():
                                        if part.get_content_type() == "text/plain":
                                            body += part.get_payload(decode=True).decode(errors='ignore')
                                else:
                                    body = msg.get_payload(decode=True).decode(errors='ignore')

                                match = re.search(r'\b\d{6}\b', body)
                                if match:
                                    otp = match.group()
                                    raise StopIteration
                    if otp:
                        break
                except StopIteration:
                    break
                except Exception as e:
                    print(f"Error in mailbox '{mailbox}': {e}")
                    continue
        finally:
            mail.logout()

        return otp