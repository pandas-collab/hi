import React, { useState } from 'react';
import { AvailableSlots } from './AvailableSlots';
import { bookingService } from '../api/bookingService';
import { Slot } from '../types/slot';
import { Dialog } from '@headlessui/react';

interface BookSlotProps {
  onBookingSuccess?: () => void;
}

export const BookSlot: React.FC<BookSlotProps> = ({ onBookingSuccess }) => {
  const [selectedDate, setSelectedDate] = useState('');
  const [selectedLocation, setSelectedLocation] = useState('');
  const [selectedSlot, setSelectedSlot] = useState<Slot | null>(null);
  const [isBooking, setIsBooking] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [showConfirmation, setShowConfirmation] = useState(false);

  const handleSlotSelect = (slot: Slot) => {
    setSelectedSlot(slot);
    setShowConfirmation(true);
  };

  const handleBooking = async () => {
    if (!selectedSlot) return;

    try {
      setIsBooking(true);
      setError(null);
      await bookingService.bookSlot(selectedSlot.slotId);
      setShowConfirmation(false);
      setSelectedSlot(null);
      if (onBookingSuccess) {
        onBookingSuccess();
      }
    } catch (err: any) {
      setError(err.response?.data?.detail || 'Failed to book slot');
    } finally {
      setIsBooking(false);
    }
  };

  return (
    <div className="max-w-6xl mx-auto p-4">
      <div className="mb-6">
        <h1 className="text-2xl font-bold mb-4">Book an Appointment</h1>
        
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4 mb-6">
          <div>
            <label htmlFor="date" className="block text-sm font-medium mb-2">
              Select Date
            </label>
            <input
              id="date"
              type="date"
              value={selectedDate}
              onChange={(e) => setSelectedDate(e.target.value)}
              className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
              min={new Date().toISOString().split('T')[0]}
            />
          </div>
          
          <div>
            <label htmlFor="location" className="block text-sm font-medium mb-2">
              Select Location
            </label>
            <select
              id="location"
              value={selectedLocation}
              onChange={(e) => setSelectedLocation(e.target.value)}
              className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
            >
              <option value="">Choose a location...</option>
              <option value="Downtown">Downtown</option>
              <option value="North Side">North Side</option>
              <option value="South Side">South Side</option>
              <option value="East Clinic">East Clinic</option>
              <option value="West Medical">West Medical</option>
            </select>
          </div>
        </div>
      </div>

      {selectedDate && selectedLocation && (
        <AvailableSlots
          selectedDate={selectedDate}
          selectedLocation={selectedLocation}
          onSlotSelect={handleSlotSelect}
        />
      )}

      {/* Confirmation Modal */}
      {showConfirmation && selectedSlot && (
        <Dialog open={showConfirmation} onClose={() => setShowConfirmation(false)} className="relative z-50">
          <div className="fixed inset-0 flex items-center justify-center p-4">
            <Dialog.Overlay className="fixed inset-0 bg-black/30" />
            <div className="relative bg-white rounded-lg p-6 max-w-sm w-full">
              <Dialog.Title className="text-lg font-semibold mb-4">
                Confirm Booking
              </Dialog.Title>
              
              <div className="text-sm text-gray-600 mb-4">
                <p className="mb-2">
                  <strong>Date:</strong> {new Date(selectedSlot.date).toLocaleDateString()}
                </p>
                <p className="mb-2">
                  <strong>Time:</strong> {selectedSlot.time}
                </p>
                <p className="mb-2">
                  <strong>Location:</strong> {selectedSlot.location}
                </p>
                <p>
                  <strong>Available spots:</strong> {selectedSlot.available}
                </p>
              </div>

              {error && (
                <div className="bg-red-50 border border-red-200 rounded-md p-2 mb-4">
                  <p className="text-red-500 text-sm">{error}</p>
                </div>
              )}

              <div className="flex gap-3">
                <button
                  onClick={() => setShowConfirmation(false)}
                  className="flex-1 px-4 py-2 border border-gray-300 rounded-md hover:bg-gray-50"
                  disabled={isBooking}
                >
                  Cancel
                </button>
                <button
                  onClick={handleBooking}
                  className="flex-1 px-4 py-2 bg-blue-600 text-white rounded-md hover:bg-blue-700 disabled:bg-blue-400"
                  disabled={isBooking}
                >
                  {isBooking ? 'Booking...' : 'Confirm Booking'}
                </button>
              </div>
            </div>
          </div>
        </Dialog>
      )}
    </div>
  );
};
