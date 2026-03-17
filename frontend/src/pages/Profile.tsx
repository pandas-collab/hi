import React from 'react';
import { useAuth } from '../hooks/useAuth';
import { useBookings, useCancelBooking } from '../hooks/useBookings';

const Profile: React.FC = () => {
  const { user } = useAuth();
  const { data: bookings = [], isLoading } = useBookings();
  const { mutate: cancel } = useCancelBooking();

  const handleCancel = (id: number) => {
    if (confirm('Cancel this booking?')) cancel(id);
  };

  if (isLoading) return <p>Loading bookings...</p>;

  return (
    <div className="p-8">
      <h2 className="text-2xl font-bold mb-4">My Profile</h2>
      <div className="mb-8">
        <p><strong>Name:</strong> {user?.name}</p>
        <p><strong>Email:</strong> {user?.email}</p>
        <p><strong>Mobile:</strong> {user?.mobile}</p>
      </div>

      <h3 className="text-xl font-semibold mb-2">My Bookings</h3>
      {bookings.length === 0 && <p>No appointments booked.</p>}
      <ul className="space-y-4">
        {bookings.map(b => (
          <li key={b.bookingId} className="border p-4 rounded">
            <div>{b.date} at {b.time} -- {b.location}</div>
            <div className="text-sm text-gray-500">Status: {b.status}</div>
            {b.status === 'booked' && (
              <button
                onClick={() => handleCancel(b.bookingId)}
                className="mt-2 px-3 py-1 bg-red-600 text-white rounded hover:bg-red-700"
              >
                Cancel
              </button>
            )}
          </li>
        ))}
      </ul>
    </div>
  );
};

export default Profile;
