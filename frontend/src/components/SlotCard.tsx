import React from 'react';
import { Slot } from '../types/slot';

interface SlotCardProps {
  slot: Slot;
  onSelect: (slot: Slot) => void;
  isEnabled: boolean;
  isSelected?: boolean;
}

export const SlotCard: React.FC<SlotCardProps> = ({ 
  slot, 
  onSelect, 
  isEnabled, 
  isSelected = false 
}) => {
  const handleClick = () => {
    if (isEnabled) {
      onSelect(slot);
    }
  };

  const formatDate = (dateStr: string) => {
    return new Date(dateStr).toLocaleDateString('en-US', {
      month: 'short',
      day: 'numeric',
      year: 'numeric',
    });
  };

  const formatTime = (timeStr: string) => {
    const [hours, minutes] = timeStr.split(':');
    const hour = parseInt(hours);
    const period = hour >= 12 ? 'PM' : 'AM';
    const displayHour = hour % 12 || 12;
    return `${displayHour}:${minutes} ${period}`;
  };

  const baseClasses = "p-4 rounded-lg border transition-all duration-200";
  const enabledClasses = isSelected 
    ? "border-blue-600 bg-blue-50 shadow-md" 
    : "border-gray-200 hover:border-blue-400 hover:shadow-md";
  const disabledClasses = "border-gray-200 bg-gray-50 cursor-not-allowed opacity-75";

  return (
    <div
      className={`${baseClasses} ${isEnabled ? enabledClasses : disabledClasses}`}
      onClick={handleClick}
      role={isEnabled ? "button" : "presentation"}
    >
      <div className="mb-2">
        <h3 className="font-semibold text-lg text-gray-900">{formatDate(slot.date)}</h3>
        <p className="text-sm text-gray-600 mt-1">{formatTime(slot.time)}</p>
      </div>
      <p className="text-sm text-gray-600 mb-2">{slot.location}</p>
      <div className={`text-sm font-medium mt-auto ${isEnabled ? 'text-gray-900' : 'text-gray-500'}`}>
        {slot.available === 0 ? (
          'Fully booked'
        ) : (
          `${slot.available} spot${slot.available > 1 ? 's' : ''} available`
        )}
      </div>
    </div>
  );
};
