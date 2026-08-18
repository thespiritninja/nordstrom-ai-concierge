import React from 'react';

interface BadgeProps {
  children: React.ReactNode;
  variant?: 'success' | 'warning' | 'error' | 'muted' | 'primary';
  className?: string;
}

export default function Badge({ children, variant = 'muted', className = '' }: BadgeProps) {
  const baseStyles = 'inline-flex items-center px-2 py-0.5 rounded-sm text-xs font-semibold uppercase tracking-wider';
  
  const variants = {
    success: 'bg-green-50 text-green-700 border border-green-200',
    warning: 'bg-amber-50 text-amber-700 border border-amber-200',
    error: 'bg-red-50 text-red-700 border border-red-200',
    muted: 'bg-gray-50 text-gray-600 border border-gray-200',
    primary: 'bg-primary text-white',
  };

  return (
    <span className={`${baseStyles} ${variants[variant]} ${className}`}>
      {children}
    </span>
  );
}
