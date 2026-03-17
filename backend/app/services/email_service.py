import smtplib
from email.mime.text import MIMEText
from app.config import settings

class EmailService:
    @staticmethod
    def send_booking_confirmation(to_email: str, booking_details: dict):
        msg = MIMEText(
            f"Your appointment has been confirmed!\n\n"
            f"Date: {booking_details['date']}\n"
            f"Time: {booking_details['time']}\n"
            f"Location: {booking_details['location']}\n"
            f"Booking ID: {booking_details['booking_id']}"
        )
        
        msg['Subject'] = 'Appointment Booking Confirmation'
        msg['From'] = 'noreply@bookingapp.com'
        msg['To'] = to_email
        
        try:
            with smtplib.SMTP('mailhog', 1025) as server:
                server.send_message(msg)
            return True
        except Exception:
            return False
