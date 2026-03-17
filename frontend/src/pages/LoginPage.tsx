import React from 'react';
import { LoginForm } from '../components/LoginForm';

export const LoginPage: React.FC = () => {
  return (
    <div style={{ padding: '2rem' }}>
      <h1 style={{ textAlign: 'center', marginBottom: '2rem' }}>Login</h1>
      <LoginForm onSuccess={() => window.location.href = '/dashboard'} />
    </div>
  );
};

export default LoginPage;
