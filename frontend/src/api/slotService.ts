import axios from './axios';
import { Slot } from '../types/slot';

export const slotService = {
  async getSlots(date: string, location: string): Promise<Slot[]> {
    const response = await axios.get('/api/slots', {
      params: { date, location }
    });
    return response.data;
  }
};
