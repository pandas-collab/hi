export interface Booking {
  bookingId: number;
  slotId: number;
  date: string;
  time: string;
  location: string;
  status: 'booked' | 'cancelled';
}
