import React, { useState } from 'react';
import { registerUser } from '../api/auth';

export const Register = () => {
    const [form, setForm] = useState({
        email: '',
        name: '',
        password: '',
        mobile: ''
    });

    const handleSubmit = async (e) => {
        e.preventDefault();
        try {
            await registerUser(form);
            window.location.href = '/login';
        } catch (error) {
            console.error('Registration failed:', error);
        }
    };

    return (
        <form onSubmit={handleSubmit}>
            <input type="email" value={form.email} onChange={(e) => setForm({...form, email: e.target.value})} placeholder="Email" />
            <input type="text" value={form.name} onChange={(e) => setForm({...form, name: e.target.value})} placeholder="Name" />
            <input type="password" value={form.password} onChange={(e) => setForm({...form, password: e.target.value})} placeholder="Password" />
            <input type="tel" value={form.mobile} onChange={(e) => setForm({...form, mobile: e.target.value})} placeholder="Mobile" />
            <button type="submit">Register</button>
        </form>
    );
};
