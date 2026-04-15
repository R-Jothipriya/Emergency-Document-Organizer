# email_utils.py
import smtplib
from email.mime.text import MIMEText

def send_email(to_email, subject, body):
    """
    Send a simple email using Gmail SMTP.
    Make sure to use App Password for Gmail if 2FA is enabled.
    """
    sender_email = "your_email@gmail.com"       # <-- Replace with your Gmail
    sender_password = "your_app_password"       # <-- Replace with App Password

    msg = MIMEText(body)
    msg['Subject'] = subject
    msg['From'] = sender_email
    msg['To'] = to_email

    # Send email using Gmail SMTP
    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
        server.login(sender_email, sender_password)
        server.send_message(msg)