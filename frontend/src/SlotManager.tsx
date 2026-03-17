import React, { useState, useEffect } from 'react';
import { useAuth } from './AuthContext';

export const SlotManager: React.FC = () => {
  const [slots, setSlots] = useState([]);
  const { user } = useAuth();

  useEffect(() => {
    if (user) {
      // Fetch slots when authenticated
      fetch('/api/slots')
        .then(res => res.json())
        .then(setSlots)
        .catch(console.error);
    }
  }, [user]);

  return (
    <div>
      <h3>Available Slots</h3>
      {slots.map((slot: any) => (
        <div key={slot.id}>
          <span>{slot.title}</span>
          <span>{new Date(slot.start_time).toLocaleString()}</span>
        </div>
      ))}
    </div>
  );
};
