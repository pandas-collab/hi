import { FC } from 'react';

interface AlertProps {
  message: string;
  type: 'success' | 'error';
}

export const Alert: FC<AlertProps> = ({ message, type }) => {
  const baseClasses = 'px-4 py-3 rounded-md mb-4';
  const typeClasses = {
    success: 'bg-green-100 border border-green-400 text-green-700',
    error: 'bg-red-100 border border-red-400 text-red-700',
  };
  
  return (
    <div className={`${baseClasses} ${typeClasses[type]}`} role="alert">
      {message}
    </div>
  );
};
