import React from 'react';
import { useForm } from 'react-hook-form';
import { useMutation } from '@tanstack/react-query';
import axios from '../api/axios';

interface RegisterForm {
  email: string;
  name: string;
  password: string;
  mobile: string;
}

const Register: React.FC = () => {
  const { register, handleSubmit, reset } = useForm<RegisterForm>();
  
  const registerMutation = useMutation({
    mutationFn: (data: RegisterForm) => 
      axios.post('/api/users', data).then(res => res.data),
    onSuccess: () => {
      reset();
      alert('Registration successful!');
    },
    onError: (error: any) => {
      alert(error.response?.data?.detail || 'Registration failed');
    }
  });

  return (
    <form onSubmit={handleSubmit((data) => registerMutation.mutate(data))}>
      <input {...register('email', { required: true })} type="email" placeholder="Email" />
      <input {...register('name', { required: true })} placeholder="Name" />
      <input {...register('password', { required: true })} type="password" placeholder="Password" />
      <input {...register('mobile', { required: true })} placeholder="Mobile" />
      <button type="submit" disabled={registerMutation.isPending}>
        {registerMutation.isPending ? 'Registering...' : 'Register'}
      </button>
    </form>
  );
};

export default Register;
