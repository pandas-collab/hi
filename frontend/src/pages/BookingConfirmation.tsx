import React from 'react';
import { useLocation, Link } from 'react-router-dom';
import { Alert, Container, Button } from 'react-bootstrap';

export const BookingConfirmation: React.FC = () => {
  const location = useLocation();
  const { booking } = location.state || {};

  return (
    <Container className="mt-5">
      <Alert variant="success">
        <h4>Booking Confirmed!</h4>
        {booking && (
          <div>
            <p>Booking ID: {booking.id}</p>
            <p>Slot: {new Date(booking.slot.startTime).toLocaleString()}</p>
          </div>
        )}
        <Link to="/dashboard">
          <Button variant="primary" className="mt-3">Back to Dashboard</Button>
        </Link>
      </Alert>
    </Container>
  );
};
