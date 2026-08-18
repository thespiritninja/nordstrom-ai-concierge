import { CartItem } from '../../types';
import { Trash2, Plus, Minus } from 'lucide-react';

interface CartLineItemProps {
  item: CartItem;
  onUpdateQuantity: (qty: number) => void;
  onRemove: () => void;
}

export default function CartLineItem({ item, onUpdateQuantity, onRemove }: CartLineItemProps) {
  // Simple deterministic background color selection matching product cards
  const colors = [
    'bg-stone-100 text-stone-600',
    'bg-zinc-100 text-zinc-600',
    'bg-slate-100 text-slate-600',
    'bg-neutral-100 text-neutral-600',
  ];
  const colorIndex = item.product_name.charCodeAt(0) % colors.length;
  const placeholderClass = colors[colorIndex];

  return (
    <div className="flex items-start py-6 border-b border-gray-150 last:border-0">
      {/* Thumbnail */}
      <div className={`w-20 h-24 flex items-center justify-center font-serif text-xl font-bold select-none flex-shrink-0 ${placeholderClass}`}>
        {item.brand.charAt(0)}
      </div>

      {/* Info details */}
      <div className="ml-4 flex-grow flex flex-col justify-between h-24">
        <div>
          <div className="flex justify-between">
            <div>
              <p className="text-[10px] font-bold text-gray-500 uppercase tracking-widest font-sans mb-0.5">
                {item.brand}
              </p>
              <h4 className="font-serif text-sm font-semibold text-primary">
                {item.product_name}
              </h4>
              <p className="text-xs text-gray-400 font-sans mt-0.5">
                Color: {item.color} | Size: {item.size}
              </p>
            </div>
            <span className="font-sans text-sm font-semibold text-primary">
              ${(Number(item.price) * item.quantity).toFixed(2)}
            </span>
          </div>
        </div>

        {/* Action Controls */}
        <div className="flex items-center justify-between mt-auto">
          {/* Quantity Stepper */}
          <div className="flex items-center border border-gray-250 rounded-sm">
            <button
              onClick={() => onUpdateQuantity(Math.max(1, item.quantity - 1))}
              disabled={item.quantity <= 1}
              className="p-1.5 hover:bg-gray-55 disabled:opacity-30 disabled:hover:bg-transparent"
              aria-label="Decrease Quantity"
            >
              <Minus className="w-3 h-3 text-primary" />
            </button>
            <span className="px-3.5 text-xs font-semibold text-primary font-sans">
              {item.quantity}
            </span>
            <button
              onClick={() => onUpdateQuantity(item.quantity + 1)}
              className="p-1.5 hover:bg-gray-55"
              aria-label="Increase Quantity"
            >
              <Plus className="w-3 h-3 text-primary" />
            </button>
          </div>

          {/* Remove CTA */}
          <button
            onClick={onRemove}
            className="flex items-center text-gray-400 hover:text-red-500 transition-colors duration-200 text-xs font-semibold uppercase tracking-wider font-sans"
          >
            <Trash2 className="w-4 h-4 mr-1" />
            <span>Remove</span>
          </button>
        </div>
      </div>
    </div>
  );
}
