import React from 'react';
import { Booking } from '../api/bookingService';
import { useCancelBooking } from '../api/bookingService';
import { useQueryClient } from '@tanstack/react-query';

interface BookingCardProps {
  booking: Booking;
}

const BookingCard: React.FC<BookingCardProps> = ({ booking }) => {
  const queryClient = useQueryClient();
  const cancelMutation = useCancelBooking();
  
  const handleCancel = () => {
    cancelMutation.mutate(booking.id, {
      onSuccess: () => {
        queryClient.invalidateQueries({ queryKey: ['bookings'] });
      },
    });
  };
  
  const isCancelled = booking.status === 'cancelled';
  
  return (
    <div className="border rounded-lg p-4 mb-4 bg-white">
      <h3 className="font-semibold text-lg">
        Appointment for {new Date(booking.slot?.date || '').toLocaleDateString()}
      </h3>
      <p className="text-gray-600">
        Time: {booking.slot?.time} ({booking.slot?.duration} minutes)
      </p>
      <p className="text-gray-600">
        Status: <span className={isCancelled ? 'text-red-600' : 'text-green-600'}>{booking.status}</span>
      </p>
      {!isCancelled && (
        <button
          onClick={handleCancel}
          disabled={cancelMutation.isPending}
          className="mt-2 px-4 py-2 bg-red-500 text-white rounded hover:bg-red-600 disabled:opacity-50"
        >
          {cancelMutation.isPending ? 'Cancelling...' : 'Cancel Booking'}
        </button>
      )}
    </div>
  );
};

export default BookingCard;
