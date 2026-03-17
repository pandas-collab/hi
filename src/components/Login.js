import React, { useState } from 'react';
import { loginUser } from '../api/auth';

export const Login = () => {
    const [form, setForm] = useState({
        email: '',
        password: ''
    });

    const handleSubmit = async (e) => {
        e.preventDefault();
        try {
            const response = await loginUser(form);
            localStorage.setItem('token', response.access_token);
            window.location.href = '/dashboard';
        } catch (error) {
            console.error('Login failed:', error);
        }
    };

    return (
        <form onSubmit={handleSubmit}>
            <input type="email" value={form.email} onChange={(e) => setForm({...form, email: e.target.value})} placeholder="Email" />
            <input type="password" value={form.password} onChange={(e) => setForm({...form, password: e.target.value})} placeholder="Password" />
            <button type="submit">Login</button>
        </form>
    );
};
