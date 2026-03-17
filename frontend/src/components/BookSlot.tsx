import React, { useState } from 'react';
import { useMutation, useQueryClient } from '@tanstack/react-query';
import axios from 'axios';

interface BookingData {
  slotId: number;
}

interface BookingResponse {
  id: number;
  slot_id: number;
  user_id: number;
  confirmation_code: string;
}

const BookSlot: React.FC = () => {
  const [slotId, setSlotId] = useState('');
  const queryClient = useQueryClient();

  const mutation = useMutation<BookingResponse, Error, BookingData>({
    mutationFn: (data) => axios.post('/api/bookings', data).then(res => res.data),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['availableSlots'] });
      alert('Booking confirmed!');
      setSlotId('');
    },
  });

  const handleBook = () => {
    if (!slotId) return;
    mutation.mutate({ slotId: parseInt(slotId) });
  };

  return (
    <div className="space-y-4">
      <h2>Book an Appointment</h2>
      <input
        type="number"
        placeholder="Enter Slot ID"
        value={slotId}
        onChange={(e) => setSlotId(e.target.value)}
        className="border p-2"
      />
      <button 
        onClick={handleBook} 
        disabled={!slotId || mutation.isPending}
        className="bg-blue-500 text-white p-2 rounded"
      >
        {mutation.isPending ? 'Booking...' : 'Book Slot'}
      </button>
    </div>
  );
};

export default BookSlot;
