import { useNavigate } from 'react-router-dom';
import { useDispatch } from 'react-redux';
import { showToast } from '../../app/appContextSlice';
import {
  useGetCartQuery,
  useUpdateCartItemMutation,
  useRemoveCartItemMutation,
  useCheckoutCartMutation,
} from './cartApi';
import CartLineItem from '../../components/Cart/CartLineItem';
import Button from '../../components/Common/Button';
import Spinner from '../../components/Common/Spinner';
import { ShoppingBag } from 'lucide-react';

export default function CartPage() {
  const navigate = useNavigate();
  const dispatch = useDispatch();
  const { data: cart, isLoading } = useGetCartQuery();
  const [updateCartItem] = useUpdateCartItemMutation();
  const [removeCartItem] = useRemoveCartItemMutation();
  const [checkoutCart, { isLoading: isCheckingOut }] = useCheckoutCartMutation();

  const handleUpdateQuantity = async (itemId: string, quantity: number) => {
    try {
      await updateCartItem({ item_id: itemId, quantity }).unwrap();
    } catch {
      dispatch(showToast({ message: 'Failed to update quantity.', type: 'error' }));
    }
  };

  const handleRemove = async (itemId: string) => {
    try {
      await removeCartItem(itemId).unwrap();
      dispatch(showToast({ message: 'Item removed from cart.', type: 'success' }));
    } catch {
      dispatch(showToast({ message: 'Failed to remove item.', type: 'error' }));
    }
  };

  const handleCheckout = async () => {
    try {
      await checkoutCart().unwrap();
      dispatch(showToast({ message: 'Order placed successfully!', type: 'success' }));
      navigate('/');
    } catch {
      dispatch(showToast({ message: 'Checkout failed. Please try again.', type: 'error' }));
    }
  };

  if (isLoading) {
    return (
      <div className="max-w-3xl mx-auto px-4 py-16 flex justify-center">
        <Spinner className="w-10 h-10 text-primary" />
      </div>
    );
  }

  const items = cart?.items ?? [];

  if (items.length === 0) {
    return (
      <div className="max-w-3xl mx-auto px-4 py-24 text-center">
        <ShoppingBag className="w-14 h-14 text-gray-300 mx-auto mb-6" />
        <h2 className="font-serif text-2xl font-bold text-primary mb-3">Your bag is empty</h2>
        <p className="text-gray-500 mb-8 text-sm">Looks like you haven't added anything yet.</p>
        <Button variant="primary" onClick={() => navigate('/')}>
          Continue Shopping
        </Button>
      </div>
    );
  }

  return (
    <div className="max-w-3xl mx-auto px-4 sm:px-6 lg:px-8 py-10">
      <h1 className="font-serif text-3xl font-bold text-primary mb-8 tracking-tight">Your Bag</h1>

      <div className="grid lg:grid-cols-3 gap-10">
        {/* Line Items */}
        <div className="lg:col-span-2">
          {items.map((item) => (
            <CartLineItem
              key={item.id}
              item={item}
              onUpdateQuantity={(qty) => handleUpdateQuantity(item.id, qty)}
              onRemove={() => handleRemove(item.id)}
            />
          ))}
        </div>

        {/* Order Summary */}
        <div className="lg:col-span-1">
          <div className="bg-gray-50 border border-gray-100 p-6 rounded-sm sticky top-24">
            <h2 className="font-serif text-lg font-semibold text-primary mb-4">Order Summary</h2>
            <div className="flex justify-between text-sm text-gray-600 mb-2 font-sans">
              <span>Subtotal ({items.length} {items.length === 1 ? 'item' : 'items'})</span>
              <span className="font-semibold text-primary">${Number(cart?.subtotal ?? 0).toFixed(2)}</span>
            </div>
            <div className="flex justify-between text-sm text-gray-400 mb-5 font-sans">
              <span>Shipping</span>
              <span>Free</span>
            </div>
            <div className="border-t border-gray-200 pt-4 mb-6 flex justify-between font-serif font-bold text-primary">
              <span>Total</span>
              <span>${Number(cart?.subtotal ?? 0).toFixed(2)}</span>
            </div>
            <Button
              variant="primary"
              size="lg"
              className="w-full justify-center"
              onClick={handleCheckout}
              isLoading={isCheckingOut}
            >
              Place Order
            </Button>
          </div>
        </div>
      </div>
    </div>
  );
}
