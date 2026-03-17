export interface Slot {
  slotId: number;
  date: string;
  time: string;
  location: string;
  capacity: number;
  available: number;
}

export interface BookingResponse {
  bookingId: number;
  slotId: number;
  date: string;
  time: string;
  location: string;
}

export interface Booking {
  bookingId: number;
  slotId: number;
  date: string;
  time: string;
  location: string;
  status: 'booked' | 'cancelled';
}

export interface SlotResponse {
  slots: Slot[];
}
