import React, { useState } from 'react';
import Button from './Button';
import Input from './Input';

interface ComingSoonProps {
  title: string;
  description: string;
  features?: { title: string; desc: string }[];
}

export default function ComingSoon({ title, description, features = [] }: ComingSoonProps) {
  const [email, setEmail] = useState('');
  const [submitted, setSubmitted] = useState(false);

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (email) {
      setSubmitted(true);
    }
  };

  return (
    <div className="max-w-4xl mx-auto px-4 py-16 text-center">
      {/* Icon */}
      <div className="flex justify-center mb-6">
        <div className="w-16 h-16 bg-accent/10 rounded-full flex items-center justify-center text-accent animate-pulse">
          <svg
            className="w-8 h-8"
            fill="none"
            viewBox="0 0 24 24"
            stroke="currentColor"
            strokeWidth="1.5"
          >
            <path
              strokeLinecap="round"
              strokeLinejoin="round"
              d="M9.813 15.904L9 21l8.904-4.474m-8.904-.622L4 12l8.904-4.474m.122 8.358l-.122-8.358M21 12a9 9 0 11-18 0 9 9 0 0118 0z"
            />
          </svg>
        </div>
      </div>

      <h1 className="font-serif text-4xl md:text-5xl text-primary font-bold mb-4 tracking-tight">
        {title}
      </h1>
      <p className="text-gray-600 text-lg max-w-2xl mx-auto mb-8 font-light leading-relaxed">
        {description}
      </p>

      {/* Form */}
      <div className="max-w-md mx-auto mb-16 bg-white p-6 border border-gray-100 shadow-sm rounded-sm">
        {submitted ? (
          <div className="text-green-700 font-medium py-2">
            ✨ Thank you! We will notify you at <span className="font-semibold">{email}</span> as soon as we launch.
          </div>
        ) : (
          <form onSubmit={handleSubmit} className="flex flex-col sm:flex-row gap-2">
            <Input
              type="email"
              placeholder="Enter your email address"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              className="sm:mb-0"
              required
            />
            <Button type="submit" variant="primary" className="whitespace-nowrap h-10 sm:mt-0 mt-2">
              Notify Me
            </Button>
          </form>
        )}
      </div>

      {/* Features */}
      {features.length > 0 && (
        <div>
          <h2 className="font-serif text-2xl text-primary font-semibold mb-8 uppercase tracking-wide">
            What to Expect
          </h2>
          <div className="grid md:grid-cols-3 gap-8">
            {features.map((feature, idx) => (
              <div key={idx} className="bg-white p-6 border border-gray-100 shadow-sm text-left hover:border-accent/40 transition-all duration-300">
                <div className="text-accent font-serif text-2xl font-bold mb-2">0{idx + 1}</div>
                <h3 className="font-serif text-lg font-semibold text-primary mb-2">{feature.title}</h3>
                <p className="text-gray-500 text-sm leading-relaxed">{feature.desc}</p>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}
