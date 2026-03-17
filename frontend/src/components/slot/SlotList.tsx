import React from 'react';
import { Slot } from '../../types/slot';
import { SlotCard } from './SlotCard';

interface SlotListProps {
  slots: Slot[];
  onBookSlot: (slotId: number) => void;
  bookedSlotIds?: number[];
}

export const SlotList: React.FC<SlotListProps> = ({ 
  slots, 
  onBookSlot, 
  bookedSlotIds = [] 
}) => {
  if (slots.length === 0) {
    return (
      <p className="text-center text-gray-500 py-8">
        No available slots for the selected criteria.
      </p>
    );
  }

  return (
    <div className="space-y-4">
      {slots.map(slot => (
        <SlotCard
          key={slot.slotId}
          slot={slot}
          onBook={onBookSlot}
          isBooked={bookedSlotIds.includes(slot.slotId)}
        />
      ))}
    </div>
  );
};
