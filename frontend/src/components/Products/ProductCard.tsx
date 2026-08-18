import { Link } from 'react-router-dom';
import { ProductSummary } from '../../types';
import { Star } from 'lucide-react';

interface ProductCardProps {
  product: ProductSummary;
}

export default function ProductCard({ product }: ProductCardProps) {
  // Simple deterministic background color selection for image placeholder
  const colors = [
    'bg-stone-100 text-stone-600',
    'bg-zinc-100 text-zinc-600',
    'bg-slate-100 text-slate-600',
    'bg-neutral-100 text-neutral-600',
  ];
  const colorIndex = product.name.charCodeAt(0) % colors.length;
  const placeholderClass = colors[colorIndex];

  return (
    <div className="group bg-white border border-gray-150 relative overflow-hidden transition-all duration-300 hover:shadow-md hover:border-gray-300">
      <Link to={`/products/${product.id}`} className="block">
        {/* Product Image Placeholder */}
        <div className={`aspect-w-3 aspect-h-4 w-full h-80 flex items-center justify-center font-serif text-3xl font-extrabold ${placeholderClass} transition-transform duration-300 group-hover:scale-102 select-none`}>
          {product.brand.charAt(0)}
        </div>

        {/* Info */}
        <div className="p-4">
          <p className="text-[10px] font-bold text-gray-500 uppercase tracking-widest mb-1.5 font-sans">
            {product.brand}
          </p>
          <h3 className="font-serif text-sm font-semibold text-primary group-hover:text-accent transition-colors duration-200 truncate mb-1">
            {product.name}
          </h3>

          {/* Rating */}
          <div className="flex items-center space-x-1.5 mb-2.5">
            <div className="flex text-accent">
              {[...Array(5)].map((_, i) => (
                <Star
                  key={i}
                  className={`w-3.5 h-3.5 fill-current ${
                    i < Math.floor(product.rating) ? 'text-accent' : 'text-gray-200'
                  }`}
                />
              ))}
            </div>
            <span className="text-xs text-gray-400 font-sans">({product.rating.toFixed(1)})</span>
          </div>

          <div className="flex items-baseline justify-between">
            <span className="font-sans text-base font-medium text-primary">
              ${Number(product.price).toFixed(2)}
            </span>
          </div>

          {/* Color Swatches */}
          {product.colors && product.colors.length > 0 && (
            <div className="mt-3 flex items-center space-x-1.5">
              {product.colors.slice(0, 5).map((color, index) => {
                // Return fallback circle styles
                const swatchStyle = {
                  backgroundColor: color.toLowerCase() === 'navy' ? '#1a1a2e' : color.toLowerCase(),
                };
                return (
                  <span
                    key={index}
                    style={swatchStyle}
                    className="w-3 h-3 rounded-full border border-gray-200 block shadow-sm"
                    title={color}
                  />
                );
              })}
              {product.colors.length > 5 && (
                <span className="text-[10px] font-sans text-gray-400 font-medium">
                  +{product.colors.length - 5}
                </span>
              )}
            </div>
          )}
        </div>
      </Link>
    </div>
  );
}
