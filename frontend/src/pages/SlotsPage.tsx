import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { slotsApi } from '../api/slots';
import { SlotList } from '../components/slot/SlotList';
import { Slot } from '../types/slot';

export const SlotsPage: React.FC = () => {
  const [slots, setSlots] = useState<Slot[]>([]);
  const [loading, setLoading] = useState(true);
  const [dateFilter, setDateFilter] = useState('');
  const [locationFilter, setLocationFilter] = useState('');
  const navigate = useNavigate();

  useEffect(() => {
    loadSlots();
  }, [dateFilter, locationFilter]);

  const loadSlots = async () => {
    try {
      setLoading(true);
      const availableSlots = await slotsApi.getAvailableSlots({
        date: dateFilter || undefined,
        location: locationFilter || undefined
      });
      setSlots(availableSlots);
    } catch (error) {
      console.error('Failed to load slots:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleBookSlot = async (slotId: number) => {
    try {
      const booking = await slotsApi.bookSlot(slotId);
      navigate('/confirm', { state: { booking } });
    } catch (error) {
      alert('Failed to book slot. Please try again.');
    }
  };

  return (
    <div className="max-w-4xl mx-auto p-6">
      <h1 className="text-2xl font-bold mb-6">Available Appointment Slots</h1>
      
      <div className="mb-6 flex gap-4">
        <input
          type="date"
          value={dateFilter}
          onChange={(e) => setDateFilter(e.target.value)}
          className="px-4 py-2 border rounded"
        />
        <input
          type="text"
          placeholder="Filter by location"
          value={locationFilter}
          onChange={(e) => setLocationFilter(e.target.value)}
          className="px-4 py-2 border rounded"
        />
      </div>

      {loading ? (
        <p className="text-center">Loading slots...</p>
      ) : (
        <SlotList slots={slots} onBookSlot={handleBookSlot} />
      )}
    </div>
  );
};
