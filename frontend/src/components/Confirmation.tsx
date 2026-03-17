import React from 'react';

interface ConfirmationProps {
  message: string;
  type: 'success' | 'error' | 'info';
  onClose?: () => void;
}

const Confirmation: React.FC<ConfirmationProps> = ({ message, type, onClose }) => {
  const bgColor = {
    success: 'bg-green-100 text-green-800',
    error: 'bg-red-100 text-red-800',
    info: 'bg-blue-100 text-blue-800',
  }[type];

  return (
    <div className={`p-4 rounded-md ${bgColor} flex items-center justify-between`}>
      <span>{message}</span>
      {onClose && (
        <button onClick={onClose} className="ml-4 font-bold">
          ×
        </button>
      )}
    </div>
  );
};

export default Confirmation;
