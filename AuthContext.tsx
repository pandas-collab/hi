import React, { createContext, useContext, useState, ReactNode } from 'react';
import axios from './axios';

interface AuthContextType {
  user: any;
  token: string | null;
  login: (email: string, password: string) => Promise<void>;
  adminLogin: (username: string, password: string) => Promise<void>;
  logout: () => void;
}

const AuthContext = createContext<AuthContextType>({} as AuthContextType);

export const useAuth = () => useContext(AuthContext);

export const AuthProvider: React.FC<{ children: ReactNode }> = ({ children }) => {
  const [user, setUser] = useState(null);
  const [token, setToken] = useState<string | null>(localStorage.getItem('token'));

  const login = async (email: string, password: string) => {
    const { data } = await axios.post('/api/tokens', { email, password });
    setToken(data.access_token);
    localStorage.setItem('token', data.access_token);
  };

  const adminLogin = async (username: string, password: string) => {
    const formData = new FormData();
    formData.append('username', username);
    formData.append('password', password);
    
    const { data } = await axios.post('/api/admin/login', formData, {
      headers: { 'Content-Type': 'multipart/form-data' }
    });
    setToken(data.access_token);
    localStorage.setItem('adminToken', data.access_token);
  };

  const logout = () => {
    setToken(null);
    setUser(null);
    localStorage.removeItem('token');
    localStorage.removeItem('adminToken');
  };

  return (
    <AuthContext.Provider value={{ user, token, login, adminLogin, logout }}>
      {children}
    </AuthContext.Provider>
  );
};
