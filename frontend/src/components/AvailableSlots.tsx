import React, { useState, useEffect } from 'react';
import { slotService } from '../api/slotService';
import { Slot } from '../types/slot';
import { LoadingSpinner } from './LoadingSpinner';
import { ErrorDisplay } from './ErrorDisplay';
import { SlotCard } from './SlotCard';

interface AvailableSlotsProps {
  selectedDate: string;
  selectedLocation: string;
  onSlotSelect?: (slot: Slot) => void;
}

export const AvailableSlots: React.FC<AvailableSlotsProps> = ({
  selectedDate,
  selectedLocation,
  onSlotSelect,
}) => {
  const [slots, setSlots] = useState<Slot[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [selectedSlot, setSelectedSlot] = useState<Slot | null>(null);

  useEffect(() => {
    const fetchSlots = async () => {
      if (!selectedDate || !selectedLocation) {
        setSlots([]);
        setLoading(false);
        return;
      }

      try {
        setLoading(true);
        setError(null);
        const data = await slotService.getSlots(selectedDate, selectedLocation);
        setSlots(data);
      } catch (err) {
        setError('Failed to load available slots. Please try again.');
        console.error(err);
      } finally {
        setLoading(false);
      }
    };

    fetchSlots();
  }, [selectedDate, selectedLocation]);

  const handleSlotSelect = (slot: Slot) => {
    if (slot.available > 0) {
      setSelectedSlot(slot);
      if (onSlotSelect) {
        onSlotSelect(slot);
      }
    }
  };

  if (loading) return <LoadingSpinner />;
  if (error) return <ErrorDisplay message={error} />;
  if (slots.length === 0) return <ErrorDisplay message="No slots available for this date and location." />;

  return (
    <div className="w-full">
      <h2 className="text-xl font-semibold mb-4">Available Time Slots</h2>
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        {slots.map((slot) => (
          <SlotCard
            key={slot.slotId}
            slot={slot}
            onSelect={handleSlotSelect}
            isEnabled={slot.available > 0}
            isSelected={selectedSlot?.slotId === slot.slotId}
          />
        ))}
      </div>
    </div>
  );
};
