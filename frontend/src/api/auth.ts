import axios from './axios';

export interface LoginData {
  email: string;
  password: string;
}

export async function login(email: string, password: string) {
  const response = await axios.post('/tokens', {
    email,
    password
  });
  
  if (response.data.access_token) {
    localStorage.setItem('token', response.data.access_token);
    axios.defaults.headers.common['Authorization'] = `Bearer ${response.data.access_token}`;
  }
  
  return response.data;
}

export async function getCurrentUser() {
  const response = await axios.get('/users/me');
  return response.data;
}

export function logout() {
  localStorage.removeItem('token');
  delete axios.defaults.headers.common['Authorization'];
}
