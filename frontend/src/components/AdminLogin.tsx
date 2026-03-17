import React from 'react';

interface Props {
  onLogin: (email: string, password: string) => Promise<void>;
}

export const AdminLogin: React.FC<Props> = ({ onLogin }) => {
  const [email, setEmail] = React.useState('');
  const [password, setPassword] = React.useState('');

  return (
    <div>
      <h2>Admin Login</h2>
      <form onSubmit={(e) => {
        e.preventDefault();
        onLogin(email, password);
      }}>
        <input type="email" value={email} onChange={(e) => setEmail(e.target.value)} />
        <input type="password" value={password} onChange={(e) => setPassword(e.target.value)} />
        <button type="submit">Login</button>
      </form>
    </div>
  );
};
