import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from ..config import settings

class EmailService:
    @staticmethod
    def send_booking_confirmation(email: str, booking_details: dict):
        try:
            msg = MIMEMultipart()
            msg['From'] = settings.SMTP_FROM
            msg['To'] = email
            msg['Subject'] = "Booking Confirmation"
            
            body = f"""
            Dear {booking_details.get('name', 'Valued Customer')},
            
            Your booking has been confirmed!
            Booking ID: {booking_details['bookingId']}
            Date: {booking_details['date']}
            Time: {booking_details['time']}
            Location: {booking_details['location']}
            
            Thank you for choosing our service.
            """
            
            msg.attach(MIMEText(body, 'plain'))
            
            server = smtplib.SMTP('mailhog', 1025)
            server.send_message(msg)
            server.quit()
            
            return True
        except Exception:
            return False
