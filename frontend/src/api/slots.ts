import axios from 'axios';
import { Slot, BookingResponse, Booking } from '../types/slot';

const API_BASE = '/api';

interface SlotsQuery {
  date?: string;
  location?: string;
}

export const slotsApi = {
  async getAvailableSlots(query: SlotsQuery = {}): Promise<Slot[]> {
    const params = new URLSearchParams();
    if (query.date) params.append('date', query.date);
    if (query.location) params.append('location', query.location);
    
    const response = await axios.get(`${API_BASE}/slots?${params}`);
    return response.data;
  },

  async bookSlot(slotId: number): Promise<BookingResponse> {
    const token = localStorage.getItem('authToken');
    const response = await axios.post(
      `${API_BASE}/bookings`,
      { slotId },
      { headers: { Authorization: `Bearer ${token}` } }
    );
    return response.data;
  },

  async getUserBookings(): Promise<Booking[]> {
    const token = localStorage.getItem('authToken');
    const response = await axios.get(`${API_BASE}/bookings`, {
      headers: { Authorization: `Bearer ${token}` }
    });
    return response.data;
  }
};
