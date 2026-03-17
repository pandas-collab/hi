import React from 'react';

interface ErrorDisplayProps {
  message: string;
}

export const ErrorDisplay: React.FC<ErrorDisplayProps> = ({ message }) => (
  <div className="bg-red-50 border border-red-200 rounded-md p-4">
    <p className="text-red-500 text-center">{message}</p>
  </div>
);
