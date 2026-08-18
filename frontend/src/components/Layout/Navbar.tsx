import React, { useState } from 'react';
import { Link, useNavigate, useSearchParams } from 'react-router-dom';
import { useSelector, useDispatch } from 'react-redux';
import { RootState } from '../../app/store';
import { logout } from '../../app/appContextSlice';
import { ShoppingBag, Search, Sparkles, User, LogOut, Menu, X } from 'lucide-react';
import Button from '../Common/Button';

export default function Navbar() {
  const navigate = useNavigate();
  const dispatch = useDispatch();
  const [searchParams] = useSearchParams();
  
  const { isAuthenticated, customer } = useSelector((state: RootState) => state.auth);
  const cartItemCount = useSelector((state: RootState) => state.ui.cartItemCount);
  
  const [searchQuery, setSearchQuery] = useState(searchParams.get('q') || '');
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false);

  const handleSearchSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (searchQuery.trim()) {
      navigate(`/?q=${encodeURIComponent(searchQuery.trim())}`);
    } else {
      navigate('/');
    }
  };

  const handleLogout = () => {
    dispatch(logout());
    navigate('/login');
  };

  return (
    <nav className="sticky top-0 z-50 bg-primary text-white border-b border-gray-800 shadow-md">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex items-center justify-between h-16">
          {/* Logo */}
          <div className="flex items-center">
            <Link to="/" className="flex items-center space-x-2">
              <span className="font-serif text-2xl font-bold tracking-widest text-white hover:text-accent transition-colors duration-200">
                NORDSTROM
              </span>
              <span className="hidden sm:inline-block px-1.5 py-0.5 text-[10px] font-semibold bg-accent text-primary uppercase tracking-wider rounded-sm font-sans">
                AI Concierge
              </span>
            </Link>
          </div>

          {/* Search bar */}
          <div className="hidden md:flex flex-grow max-w-lg mx-8">
            <form onSubmit={handleSearchSubmit} className="relative w-full">
              <input
                type="text"
                placeholder="Search products, brands, colors..."
                value={searchQuery}
                onChange={(e) => setSearchQuery(e.target.value)}
                className="w-full bg-gray-900/60 border border-gray-800 text-white placeholder-gray-400 text-sm px-4 py-2 pl-10 focus:outline-none focus:border-accent focus:ring-1 focus:ring-accent rounded-sm transition-all duration-200"
              />
              <Search className="absolute left-3 top-2.5 w-4 h-4 text-gray-400" />
            </form>
          </div>

          {/* Nav links / controls */}
          <div className="hidden md:flex items-center space-x-6">
            <Link
              to="/concierge"
              className="flex items-center text-sm font-semibold tracking-wider hover:text-accent transition-colors duration-200 uppercase"
            >
              <Sparkles className="w-4 h-4 mr-1.5 text-accent animate-pulse" />
              AI Concierge
            </Link>

            <Link
              to="/cart"
              className="relative p-1.5 hover:text-accent transition-colors duration-200"
              aria-label="View Cart"
            >
              <ShoppingBag className="w-6 h-6" />
              {cartItemCount > 0 && (
                <span className="absolute -top-1.5 -right-1.5 bg-accent text-primary text-[10px] font-bold w-5 h-5 rounded-full flex items-center justify-center border border-primary animate-bounce">
                  {cartItemCount}
                </span>
              )}
            </Link>

            {isAuthenticated ? (
              <div className="flex items-center space-x-4 border-l border-gray-800 pl-6">
                <div className="flex items-center space-x-2 text-sm">
                  <User className="w-4 h-4 text-accent" />
                  <span className="font-medium text-gray-300">
                    Hi, {customer?.first_name}
                  </span>
                </div>
                <button
                  onClick={handleLogout}
                  className="p-1 hover:text-red-400 transition-colors duration-200"
                  title="Logout"
                >
                  <LogOut className="w-5 h-5" />
                </button>
              </div>
            ) : (
              <div className="border-l border-gray-800 pl-6">
                <Link to="/login">
                  <Button variant="accent" size="sm">
                    Sign In
                  </Button>
                </Link>
              </div>
            )}
          </div>

          {/* Mobile menu button */}
          <div className="md:hidden flex items-center space-x-4">
            <Link to="/cart" className="relative p-1.5">
              <ShoppingBag className="w-6 h-6" />
              {cartItemCount > 0 && (
                <span className="absolute -top-1.5 -right-1.5 bg-accent text-primary text-[10px] font-bold w-5 h-5 rounded-full flex items-center justify-center border border-primary">
                  {cartItemCount}
                </span>
              )}
            </Link>
            <button
              onClick={() => setMobileMenuOpen(!mobileMenuOpen)}
              className="p-1 hover:text-accent transition-colors duration-200"
            >
              {mobileMenuOpen ? <X className="w-6 h-6" /> : <Menu className="w-6 h-6" />}
            </button>
          </div>
        </div>
      </div>

      {/* Mobile Menu */}
      {mobileMenuOpen && (
        <div className="md:hidden border-t border-gray-800 bg-primary px-4 pt-2 pb-4 space-y-3">
          <form onSubmit={handleSearchSubmit} className="relative w-full mb-3">
            <input
              type="text"
              placeholder="Search..."
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              className="w-full bg-gray-900 border border-gray-800 text-white placeholder-gray-400 text-sm px-4 py-2 pl-10 focus:outline-none focus:border-accent rounded-sm"
            />
            <Search className="absolute left-3 top-2.5 w-4 h-4 text-gray-400" />
          </form>

          <Link
            to="/concierge"
            onClick={() => setMobileMenuOpen(false)}
            className="flex items-center text-sm font-semibold tracking-wider hover:text-accent transition-colors duration-200 py-2 border-b border-gray-850 uppercase"
          >
            <Sparkles className="w-4 h-4 mr-1.5 text-accent" />
            AI Concierge
          </Link>

          {isAuthenticated ? (
            <div className="py-2">
              <div className="flex items-center justify-between mb-4">
                <span className="text-sm font-medium text-gray-300">
                  Logged in as {customer?.first_name} {customer?.last_name}
                </span>
                <button
                  onClick={() => {
                    setMobileMenuOpen(false);
                    handleLogout();
                  }}
                  className="flex items-center text-sm text-red-400 hover:text-red-300 transition-colors"
                >
                  <LogOut className="w-4 h-4 mr-1" /> Logout
                </button>
              </div>
            </div>
          ) : (
            <div className="pt-2">
              <Link to="/login" onClick={() => setMobileMenuOpen(false)}>
                <Button variant="accent" size="sm" className="w-full">
                  Sign In
                </Button>
              </Link>
            </div>
          )}
        </div>
      )}
    </nav>
  );
}
