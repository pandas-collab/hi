import React from 'react';
import { useQuery } from '@tanstack/react-query';
import { getAvailableSlots } from './axios';

interface Slot {
  id: number;
  startTime: string;
  endTime: string;
  isBooked: boolean;
}

interface AvailableSlotsProps {
  selectedDate: string;
  onSlotSelect: (slot: Slot) => void;
}

export const AvailableSlots: React.FC<AvailableSlotsProps> = ({ selectedDate, onSlotSelect }) => {
  const { data: slots, isLoading, error } = useQuery({
    queryKey: ['slots', selectedDate],
    queryFn: () => getAvailableSlots(selectedDate),
    enabled: !!selectedDate
  });

  if (isLoading) return <div className="text-center py-4">Loading available slots...</div>;
  if (error) return <div className="text-red-500 py-4">Error loading slots</div>;

  return (
    <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4 mt-4">
      {slots?.map((slot: Slot) => (
        <div
          key={slot.id}
          className={`p-4 border rounded-lg cursor-pointer transition-colors ${
            slot.isBooked 
              ? 'bg-gray-200 text-gray-500 cursor-not-allowed' 
              : 'bg-white hover:bg-blue-50 border-blue-300'
          }`}
          onClick={() => !slot.isBooked && onSlotSelect(slot)}
        >
          <p className="font-medium">
            {new Date(slot.startTime).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })}
            {' - '}
            {new Date(slot.endTime).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })}
          </p>
          <p className="text-sm">{slot.isBooked ? 'Booked' : 'Available'}</p>
        </div>
      ))}
    </div>
  );
};
