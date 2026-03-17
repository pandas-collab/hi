import React from 'react';
import { useLocation, Link } from 'react-router-dom';
import { BookingResponse } from '../types/slot';

export const ConfirmPage: React.FC = () => {
  const location = useLocation();
  const booking = location.state?.booking as BookingResponse;

  if (!booking) {
    return <Navigate to="/slots" replace />;
  }

  return (
    <div className="max-w-2xl mx-auto p-6">
      <div className="bg-green-50 border border-green-200 rounded-lg p-8 text-center">
        <h1 className="text-3xl font-bold text-green-800 mb-4">
          Booking Confirmed!
        </h1>
        
        <div className="bg-white rounded-lg p-6 mt-6">
          <h2 className="text-xl font-semibold mb-4">Appointment Details</h2>
          <div className="text-left space-y-2">
            <p><span className="font-medium">Booking ID:</span> {booking.bookingId}</p>
            <p><span className="font-medium">Date:</span> {booking.date}</p>
            <p><span className="font-medium">Time:</span> {booking.time}</p>
            <p><span className="font-medium">Location:</span> {booking.location}</p>
          </div>
        </div>

        <div className="mt-8 flex gap-4 justify-center">
          <Link
            to="/slots"
            className="px-6 py-2 bg-blue-600 text-white rounded hover:bg-blue-700"
          >
            Book More Slots
          </Link>
          <Link
            to="/dashboard"
            className="px-6 py-2 bg-gray-300 text-gray-700 rounded hover:bg-gray-400"
          >
            Go to Dashboard
          </Link>
        </div>
      </div>
    </div>
  );
};

// Add missing import
import { Navigate } from 'react-router-dom';
