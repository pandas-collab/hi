import api from '../api/axios';
import { RegisterRequest, RegisterResponse, ApiError } from '../types/api';

export const createUser = async (userData: RegisterRequest): Promise<RegisterResponse> => {
  try {
    const response = await api.post('/users', userData);
    return response.data;
  } catch (error: any) {
    if (error.response?.data?.detail) {
      throw new Error(error.response.data.detail);
    }
    throw new Error('Failed to create user');
  }
};
