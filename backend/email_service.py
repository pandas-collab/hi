import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os

SMTP_SERVER = os.getenv("SMTP_SERVER", "mailhog")
SMTP_PORT = int(os.getenv("SMTP_PORT", "1025"))
FROM_EMAIL = "no-reply@bookingsystem.com"

def send_booking_email(action_type: str, to_email: str, slot_title: str, start_time):
    """Send email for booking confirmations/cancellations"""
    subject = f"Booking {action_type.title()} - {slot_title}"
    
    body = f"""
    Your booking has been {action_type}.
    
    Title: {slot_title}
    Date & Time: {start_time}
    
    Thank you for using our booking system.
    """
    
    msg = MIMEMultipart()
    msg['From'] = FROM_EMAIL
    msg['To'] = to_email
    msg['Subject'] = subject
    
    msg.attach(MIMEText(body, 'plain'))
    
    try:
        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.send_message(msg)
        print(f"Email sent to {to_email}")
    except Exception as e:
        print(f"Failed to send email: {e}")
