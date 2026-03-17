import React, { useState, useEffect } from 'react';
import axios from 'axios';
import AuthContext from '../contexts/AuthContext';

const Bookings = () => {
  const [bookings, setBookings] = useState([]);
  const { user } = React.useContext(AuthContext);

  useEffect(() => {
    fetchBookings();
  }, []);

  const fetchBookings = async () => {
    try {
      const token = localStorage.getItem('token');
      const response = await axios.get('/api/bookings', {
        headers: { Authorization: `Bearer ${token}` }
      });
      setBookings(response.data);
    } catch (error) {
      console.error('Error fetching bookings:', error);
    }
  };

  const cancelBooking = async (slotId) => {
    try {
      const token = localStorage.getItem('token');
      await axios.delete(`/api/bookings/${slotId}`, {
        headers: { Authorization: `Bearer ${token}` }
      });
      alert('Booking cancelled successfully');
      fetchBookings();
    } catch (error) {
      alert('Failed to cancel booking');
    }
  };

  return (
    <div className="bookings-container">
      <h2>My Bookings</h2>
      {bookings.length === 0 ? (
        <p>No bookings found</p>
      ) : (
        <div className="bookings-list">
          {bookings.map(booking => (
            <div key={booking.id} className="booking-item">
              <h3>{booking.slot.title}</h3>
              <p>Location: {booking.slot.location}</p>
              <p>Time: {new Date(booking.slot.start_time).toLocaleString()}</p>
              <button onClick={() => cancelBooking(booking.slot_id)}>
                Cancel Booking
              </button>
            </div>
          ))}
        </div>
      )}
    </div>
  );
};

export default Bookings;
