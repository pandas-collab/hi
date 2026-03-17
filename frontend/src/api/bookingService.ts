import axios from './axios';
import { BookingResponse } from '../types/slot';

export const bookingService = {
  async bookSlot(slotId: number): Promise<BookingResponse> {
    const response = await axios.post('/api/bookings', { slotId });
    return response.data;
  },
  
  async getUserBookings() {
    const response = await axios.get('/api/bookings');
    return response.data;
  },
  
  async cancelBooking(bookingId: number) {
    await axios.delete(`/api/bookings/${bookingId}`);
  }
};
