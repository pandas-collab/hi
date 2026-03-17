import React from 'react';
import { useBookings } from '../api/bookingService';
import BookingCard from './BookingCard';
import { Loader } from 'lucide-react';

const Bookings: React.FC = () => {
  const { data: bookings, isLoading, error } = useBookings();

  if (isLoading) return <div className="flex justify-center mt-8"><Loader className="animate-spin" /></div>;
  
  if (error) return <div className="text-red-600 p-4">Error loading bookings</div>;

  if (!bookings || bookings.length === 0) {
    return <p className="text-gray-500 text-center mt-8">No bookings found</p>;
  }

  return (
    <div className="max-w-4xl mx-auto p-4">
      <h1 className="text-2xl font-bold mb-4">My Bookings</h1>
      {bookings.map((booking) => (
        <BookingCard key={booking.id} booking={booking} />
      ))}
    </div>
  );
};

export default Bookings;
