import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os

def send_verification_email(to_email: str, token: str) -> None:
    """Send email verification using MailHog"""
    smtp_server = "mailhog"
    smtp_port = 1025
    sender_email = "noreply@example.com"
    
    msg = MIMEMultipart()
    msg["From"] = sender_email
    msg["To"] = to_email
    msg["Subject"] = "Verify your email"
    
    verification_link = f"http://localhost:5479/verify?token={token}"
    body = f"""Welcome to our platform!

Please verify your email by clicking the following link:
{verification_link}

This link will expire in 24 hours."""
    
    msg.attach(MIMEText(body, "plain"))
    
    server = smtplib.SMTP(smtp_server, smtp_port)
    server.sendmail(sender_email, to_email, msg.as_string())
    server.quit()
