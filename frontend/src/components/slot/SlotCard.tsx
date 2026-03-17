import React from 'react';
import { Slot } from '../../types/slot';

interface SlotCardProps {
  slot: Slot;
  onBook: (slotId: number) => void;
  isBooked?: boolean;
}

export const SlotCard: React.FC<SlotCardProps> = ({ slot, onBook, isBooked = false }) => {
  return (
    <div className="border rounded-lg p-4 mb-4 bg-white shadow-sm">
      <div className="flex justify-between items-center">
        <div>
          <h3 className="text-lg font-semibold">{slot.location}</h3>
          <p className="text-gray-600">{slot.date} at {slot.time}</p>
          <p className="text-sm text-gray-500">
            {slot.available} of {slot.capacity} slots available
          </p>
        </div>
        <button
          onClick={() => onBook(slot.slotId)}
          disabled={slot.available === 0 || isBooked}
          className={`px-4 py-2 rounded ${
            slot.available === 0 || isBooked
              ? 'bg-gray-300 cursor-not-allowed'
              : 'bg-blue-600 text-white hover:bg-blue-700'
          }`}
        >
          {isBooked ? 'Booked' : 'Book'}
        </button>
      </div>
    </div>
  );
};
