// frontend/components/ui/Input.tsx
import React from 'react';

interface InputProps extends React.InputHTMLAttributes<HTMLInputElement> {
  // Add specific props if needed
}

const Input: React.FC<InputProps> = ({ ...props }) => {
  return (
    <input {...props} />
  );
};

export default Input;
