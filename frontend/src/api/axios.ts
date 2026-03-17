
export const getBookings = async () => {
  const { data } = await api.get('/api/bookings');
  return data;
};

export const cancelBooking = async (bookingId: number) => {
  await api.delete(`/api/bookings/${bookingId}`);
};
