import { Link } from 'react-router-dom';

export default function Footer() {
  return (
    <footer className="bg-primary text-gray-400 py-12 border-t border-gray-800">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="grid md:grid-cols-4 gap-8 mb-8">
          <div>
            <span className="font-serif text-xl font-bold tracking-widest text-white">
              NORDSTROM
            </span>
            <p className="mt-4 text-xs leading-relaxed text-gray-500">
              Nordstrom AI Concierge uses cutting-edge machine learning and agentic workflows to personalize your shopping experience.
            </p>
          </div>
          <div>
            <h4 className="font-serif text-sm font-semibold text-white uppercase tracking-wider mb-4">Shopping</h4>
            <ul className="space-y-2 text-xs">
              <li><Link to="/" className="hover:text-white transition-colors duration-200">Product Search</Link></li>
              <li><Link to="/cart" className="hover:text-white transition-colors duration-200">Shopping Cart</Link></li>
            </ul>
          </div>
          <div>
            <h4 className="font-serif text-sm font-semibold text-white uppercase tracking-wider mb-4">AI Features</h4>
            <ul className="space-y-2 text-xs">
              <li><Link to="/concierge" className="hover:text-white transition-colors duration-200">Style Concierge</Link></li>
            </ul>
          </div>
          <div>
            <h4 className="font-serif text-sm font-semibold text-white uppercase tracking-wider mb-4">Customer Service</h4>
            <ul className="space-y-2 text-xs">
              <li><span className="text-gray-500">1-800-Nordstrom</span></li>
              <li><span className="text-gray-500">support@nordstrom.com</span></li>
            </ul>
          </div>
        </div>
        <div className="border-t border-gray-850 pt-8 flex flex-col md:flex-row justify-between items-center text-xs">
          <p className="text-gray-500">
            &copy; {new Date().getFullYear()} Nordstrom AI Concierge. All rights reserved.
          </p>
          <div className="flex space-x-6 mt-4 md:mt-0">
            <span className="text-gray-500">Privacy Policy</span>
            <span className="text-gray-500">Terms & Conditions</span>
          </div>
        </div>
      </div>
    </footer>
  );
}
