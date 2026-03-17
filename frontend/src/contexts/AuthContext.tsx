import React, { createContext, useContext, useState, ReactNode } from 'react';

interface AuthData {
  access_token: string;
  token_type: string;
  expires_in: number;
}

interface AuthContextType {
  authData: AuthData | null;
  login: (data: AuthData) => void;
  logout: () => void;
}

const AuthContext = createContext<AuthContextType | undefined>(undefined);

export const useAuth = () => {
  const context = useContext(AuthContext);
  if (!context) {
    throw new Error('useAuth must be used within an AuthProvider');
  }
  return context;
};

interface AuthProviderProps {
  children: ReactNode;
}

export const AuthProvider: React.FC<AuthProviderProps> = ({ children }) => {
  const [authData, setAuthData] = useState<AuthData | null>(null);

  const login = (data: AuthData) => {
    setAuthData(data);
    localStorage.setItem('token', data.access_token);
  };

  const logout = () => {
    setAuthData(null);
    localStorage.removeItem('token');
  };

  return (
    <AuthContext.Provider value={{ authData, login, logout }}>
      {children}
    </AuthContext.Provider>
  );
};
