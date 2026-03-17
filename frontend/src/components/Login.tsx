import React from 'react';
import { useForm } from 'react-hook-form';
import { useMutation } from '@tanstack/react-query';
import axios from '../api/axios';
import { useAuth } from '../contexts/AuthContext';

interface LoginForm {
  email: string;
  password: string;
}

const Login: React.FC = () => {
  const { register, handleSubmit } = useForm<LoginForm>();
  const { login } = useAuth();
  
  const loginMutation = useMutation({
    mutationFn: (data: LoginForm) => 
      axios.post('/api/tokens', data).then(res => res.data),
    onSuccess: (data) => {
      login(data);
    },
    onError: (error: any) => {
      alert(error.response?.data?.detail || 'Login failed');
    }
  });

  return (
    <form onSubmit={handleSubmit((data) => loginMutation.mutate(data))}>
      <input {...register('email', { required: true })} type="email" placeholder="Email" />
      <input {...register('password', { required: true })} type="password" placeholder="Password" />
      <button type="submit" disabled={loginMutation.isPending}>
        {loginMutation.isPending ? 'Logging in...' : 'Login'}
      </button>
    </form>
  );
};

export default Login;
