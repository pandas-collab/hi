import React from 'react';
import { useQuery } from '@tanstack/react-query';
import axios from 'axios';

interface Slot {
  id: number;
  start_time: string;
  end_time: string;
  available: boolean;
}

const AvailableSlots: React.FC = () => {
  const { data: slots, isLoading, error } = useQuery<Slot[]>({
    queryKey: ['availableSlots'],
    queryFn: () => axios.get('/api/slots/available').then(res => res.data),
  });

  if (isLoading) return <div>Loading available slots...</div>;
  if (error) return <div>Error loading slots</div>;

  return (
    <div className="space-y-4">
      <h2>Available Appointment Slots</h2>
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        {slots?.map(slot => (
          <div key={slot.id} className="border p-4 rounded">
            <p>{new Date(slot.start_time).toLocaleString()}</p>
            <p>Duration: {(new Date(slot.end_time).getTime() - new Date(slot.start_time).getTime()) / 60000} minutes</p>
          </div>
        ))}
      </div>
    </div>
  );
};

export default AvailableSlots;
