import { useState, useEffect } from 'react';
import { useParams, Link, useNavigate } from 'react-router-dom';
import { useGetProductByIdQuery, useGetVariantInventoryQuery } from '../ProductSearch/productsApi';
import { useAddToCartMutation } from '../Cart/cartApi';
import { useDispatch, useSelector } from 'react-redux';
import { showToast } from '../../app/appContextSlice';
import { RootState } from '../../app/store';
import { Star, ShoppingBag, ArrowLeft, ShieldCheck, Truck, RefreshCw } from 'lucide-react';
import VariantSelector from '../../components/Products/VariantSelector';
import Button from '../../components/Common/Button';
import Badge from '../../components/Common/Badge';
import Spinner from '../../components/Common/Spinner';
import { ProductVariant } from '../../types';

export default function ProductDetailPage() {
  const { id } = useParams<{ id: string }>();
  const navigate = useNavigate();
  const dispatch = useDispatch();
  const isAuthenticated = useSelector((state: RootState) => state.auth.isAuthenticated);

  const { data: product, isLoading, error } = useGetProductByIdQuery(id || '');
  const [selectedVariant, setSelectedVariant] = useState<ProductVariant | null>(null);

  // Fetch inventory for selected variant
  const { data: inventoryData, isFetching: isInventoryLoading } = useGetVariantInventoryQuery(
    selectedVariant?.id || '',
    { skip: !selectedVariant?.id }
  );

  const [addToCart, { isLoading: isAddingToCart }] = useAddToCartMutation();

  // Set default variant when product is loaded
  useEffect(() => {
    if (product && product.variants && product.variants.length > 0) {
      setSelectedVariant(product.variants[0]);
    }
  }, [product]);

  if (isLoading) {
    return (
      <div className="max-w-7xl mx-auto px-4 py-16 flex justify-center items-center">
        <Spinner className="w-10 h-10 text-primary" />
      </div>
    );
  }

  if (error || !product) {
    return (
      <div className="max-w-7xl mx-auto px-4 py-16 text-center">
        <h2 className="font-serif text-2xl font-bold text-primary mb-4">Product Not Found</h2>
        <p className="text-gray-500 mb-6">The product you are looking for does not exist or has been removed.</p>
        <Link to="/">
          <Button variant="secondary">Back to Products</Button>
        </Link>
      </div>
    );
  }

  const handleAddToCart = async () => {
    if (!isAuthenticated) {
      dispatch(showToast({ message: 'Please sign in to add items to your cart.', type: 'info' }));
      navigate('/login');
      return;
    }

    if (!selectedVariant) return;

    try {
      await addToCart({
        variant_id: selectedVariant.id,
        quantity: 1,
      }).unwrap();
      dispatch(showToast({ message: `Successfully added ${product.name} to cart.`, type: 'success' }));
    } catch (err: any) {
      const errorMsg = err?.data?.detail || 'Failed to add item to cart. Please try again.';
      dispatch(showToast({ message: errorMsg, type: 'error' }));
    }
  };

  // Determine stock status and badge
  const availableQty = inventoryData?.quantity_available ?? 0;
  const isOutOfStock = availableQty <= 0;
  const isLowStock = availableQty > 0 && availableQty < 5;

  let stockBadge = <Badge variant="success">In Stock</Badge>;
  if (isOutOfStock) {
    stockBadge = <Badge variant="error">Out of Stock</Badge>;
  } else if (isLowStock) {
    stockBadge = <Badge variant="warning">Only {availableQty} Left</Badge>;
  }

  const activePrice = selectedVariant ? selectedVariant.price : product.price;

  // Background color placeholder logic matching list page
  const colors = [
    'bg-stone-100 text-stone-600',
    'bg-zinc-100 text-zinc-600',
    'bg-slate-100 text-slate-600',
    'bg-neutral-100 text-neutral-600',
  ];
  const colorIndex = product.name.charCodeAt(0) % colors.length;
  const placeholderClass = colors[colorIndex];

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      {/* Back button */}
      <Link
        to="/"
        className="inline-flex items-center text-xs font-semibold text-primary hover:text-accent uppercase tracking-wider mb-8 transition-colors duration-200"
      >
        <ArrowLeft className="w-4 h-4 mr-2" /> Back to Products
      </Link>

      <div className="grid md:grid-cols-2 gap-12">
        {/* Left Column: Product Image */}
        <div>
          <div className={`w-full aspect-w-3 aspect-h-4 min-h-[500px] flex items-center justify-center font-serif text-7xl font-extrabold ${placeholderClass} select-none border border-gray-100 shadow-sm`}>
            {product.brand.charAt(0)}
          </div>
        </div>

        {/* Right Column: Details */}
        <div className="flex flex-col justify-between">
          <div>
            {/* Brand */}
            <p className="text-xs font-bold text-gray-500 uppercase tracking-widest mb-2 font-sans">
              {product.brand}
            </p>

            {/* Title */}
            <h1 className="font-serif text-3xl font-bold text-primary mb-4 tracking-tight">
              {product.name}
            </h1>

            {/* Rating */}
            <div className="flex items-center space-x-2.5 mb-6">
              <div className="flex text-accent">
                {[...Array(5)].map((_, i) => (
                  <Star
                    key={i}
                    className={`w-4 h-4 fill-current ${
                      i < Math.floor(product.rating) ? 'text-accent' : 'text-gray-200'
                    }`}
                  />
                ))}
              </div>
              <span className="text-sm font-semibold text-primary">{product.rating.toFixed(1)}</span>
            </div>

            {/* Price & Stock */}
            <div className="flex items-center space-x-4 mb-8 pb-6 border-b border-gray-150">
              <span className="text-2xl font-semibold font-sans text-primary">
                ${Number(activePrice).toFixed(2)}
              </span>
              {isInventoryLoading ? (
                <Spinner className="w-4 h-4 text-accent" />
              ) : (
                stockBadge
              )}
            </div>

            {/* Variant Selector */}
            {product.variants && product.variants.length > 0 && (
              <div className="mb-8">
                <VariantSelector
                  variants={product.variants}
                  selectedVariantId={selectedVariant?.id || null}
                  onSelect={setSelectedVariant}
                />
              </div>
            )}

            {/* Description */}
            <div className="prose prose-sm text-gray-600 mb-8 leading-relaxed font-sans max-w-none">
              <h4 className="text-xs font-bold text-primary uppercase tracking-widest mb-2 font-sans">
                Description
              </h4>
              <p className="mb-4">{product.description}</p>
            </div>
          </div>

          {/* Add to Cart CTA */}
          <div className="pt-6 border-t border-gray-150">
            <Button
              onClick={handleAddToCart}
              variant="primary"
              size="lg"
              className="w-full flex justify-center items-center"
              disabled={isOutOfStock || isAddingToCart || isInventoryLoading}
              isLoading={isAddingToCart}
            >
              <ShoppingBag className="w-5 h-5 mr-2" />
              {isOutOfStock ? 'Sold Out' : 'Add to Bag'}
            </Button>

            {/* Guarantees */}
            <div className="grid grid-cols-3 gap-4 mt-6 text-center text-[10px] text-gray-500 uppercase tracking-wider font-bold">
              <div className="flex flex-col items-center">
                <Truck className="w-4 h-4 mb-1.5 text-gray-400" />
                <span>Free Shipping</span>
              </div>
              <div className="flex flex-col items-center border-x border-gray-200">
                <RefreshCw className="w-4 h-4 mb-1.5 text-gray-400" />
                <span>Easy Returns</span>
              </div>
              <div className="flex flex-col items-center">
                <ShieldCheck className="w-4 h-4 mb-1.5 text-gray-400" />
                <span>100% Authentic</span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
