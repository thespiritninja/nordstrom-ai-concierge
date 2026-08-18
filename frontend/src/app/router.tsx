import React from 'react';
import { createBrowserRouter, Navigate, Outlet } from 'react-router-dom';
import { useSelector } from 'react-redux';
import { RootState } from './store';
import Navbar from '../components/Layout/Navbar';
import Footer from '../components/Layout/Footer';
import ProductSearchPage from '../pages/ProductSearch';
import ProductDetailPage from '../pages/ProductDetail';
import CartPage from '../pages/Cart';
import AIConciergePage from '../pages/AIConcierge';
import LoginPage from '../pages/Login';

const ProtectedRoute = ({ children }: { children: React.ReactNode }) => {
  const isAuthenticated = useSelector((state: RootState) => state.auth.isAuthenticated);
  if (!isAuthenticated) {
    return <Navigate to="/login" replace />;
  }
  return <>{children}</>;
};

const Layout = () => {
  return (
    <div className="flex flex-col min-h-screen">
      <Navbar />
      <main className="flex-grow">
        <Outlet />
      </main>
      <Footer />
    </div>
  );
};

export const router = createBrowserRouter([
  {
    path: '/',
    element: <Layout />,
    children: [
      { index: true, element: <ProductSearchPage /> },
      { path: 'products/:id', element: <ProductDetailPage /> },
      { path: 'concierge', element: <AIConciergePage /> },
      {
        path: 'cart',
        element: (
          <ProtectedRoute>
            <CartPage />
          </ProtectedRoute>
        ),
      },
      { path: 'login', element: <LoginPage /> },
    ],
  },
]);
