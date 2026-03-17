import axios from './axios';

export interface Booking {
  id: number;
  slot: {
    date: string;
    startTime: string;
    endTime: string;
  };
  providerName: string;
}

export const getBookings = async (): Promise<Booking[]> => {
  const response = await axios.get('/api/bookings');
  return response.data;
};

export const cancelBooking = async (bookingId: number): Promise<void> => {
  await axios.delete(`/api/bookings/${bookingId}`);
};

export const createBooking = async (slotId: number): Promise<Booking> => {
  const response = await axios.post('/api/bookings', { slotId });
  return response.data;
};
