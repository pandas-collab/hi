import axios from 'axios';
const API_BASE = import.meta.env.VITE_API_URL || 'http://localhost:8000/api';

export interface Booking {
  id: number;
  slotId: number;
  userId: number;
  bookingTime: string;
  slot: { startTime: string; endTime: string };
}

export interface CreateBookingRequest {
  slotId: number;
}

export const getBookings = async (): Promise<Booking[]> => {
  const response = await axios.get(`${API_BASE}/bookings/me`, {
    headers: { Authorization: `Bearer ${localStorage.getItem('token')}` }
  });
  return response.data;
};

export const createBooking = async (data: CreateBookingRequest): Promise<Booking> => {
  const response = await axios.post(`${API_BASE}/bookings`, data, {
    headers: { Authorization: `Bearer ${localStorage.getItem('token')}` }
  });
  return response.data;
};

export const cancelBooking = async (bookingId: number): Promise<void> => {
  await axios.delete(`${API_BASE}/bookings/${bookingId}`, {
    headers: { Authorization: `Bearer ${localStorage.getItem('token')}` }
  });
};
