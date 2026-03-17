import axios from 'axios';

const api = axios.create({
  baseURL: 'http://localhost:8000/api',
});

interface LoginCredentials {
  email: string;
  password: string;
}

export const authAPI = {
  login: async (credentials: LoginCredentials) => {
    const response = await api.post('/tokens', credentials);
    return response.data;
  },
};
