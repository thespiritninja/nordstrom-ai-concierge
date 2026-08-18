import ProductCard from './ProductCard';
import { ProductSummary } from '../../types';

interface ProductGridProps {
  products: ProductSummary[];
  isLoading: boolean;
}

export default function ProductGrid({ products, isLoading }: ProductGridProps) {
  if (isLoading) {
    return (
      <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-6">
        {[...Array(8)].map((_, i) => (
          <div key={i} className="border border-gray-100 bg-white animate-pulse">
            <div className="w-full h-80 bg-gray-200" />
            <div className="p-4 space-y-3">
              <div className="h-3 w-1/4 bg-gray-200" />
              <div className="h-4 w-3/4 bg-gray-200" />
              <div className="h-3 w-1/3 bg-gray-200" />
              <div className="h-5 w-1/2 bg-gray-200" />
            </div>
          </div>
        ))}
      </div>
    );
  }

  if (products.length === 0) {
    return (
      <div className="text-center py-16 bg-white border border-gray-150">
        <svg
          className="mx-auto h-12 w-12 text-gray-400"
          fill="none"
          viewBox="0 0 24 24"
          stroke="currentColor"
        >
          <path
            strokeLinecap="round"
            strokeLinejoin="round"
            strokeWidth="1"
            d="M3 3h2l.4 2M7 13h10l4-8H5.4M7 13L5.4 5M7 13l-2.293 2.293c-.63.63-.184 1.707.707 1.707H17m0 0a2 2 0 100 4 2 2 0 000-4zm-8 2a2 2 0 11-4 0 2 2 0 014 0z"
          />
        </svg>
        <h3 className="mt-4 font-serif text-lg font-semibold text-primary">No products found</h3>
        <p className="mt-2 text-sm text-gray-500 font-sans max-w-md mx-auto">
          We couldn't find any items matching your criteria. Try adjusting your search query or removing filters.
        </p>
      </div>
    );
  }

  return (
    <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-6">
      {products.map((product) => (
        <ProductCard key={product.id} product={product} />
      ))}
    </div>
  );
}
