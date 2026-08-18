import React from 'react';
import { ProductVariant } from '../../types';

interface VariantSelectorProps {
  variants: ProductVariant[];
  selectedVariantId: string | null;
  onSelect: (variant: ProductVariant) => void;
}

export default function VariantSelector({
  variants,
  selectedVariantId,
  onSelect,
}: VariantSelectorProps) {
  // Extract unique colors
  const uniqueColors = Array.from(new Set(variants.map((v) => v.color)));
  
  // Find currently selected variant details
  const selectedVariant = variants.find((v) => v.id === selectedVariantId);
  const [activeColor, setActiveColor] = React.useState<string>(
    selectedVariant?.color || uniqueColors[0] || ''
  );

  // Filter sizes available for the active color
  const sizesForColor = variants.filter((v) => v.color === activeColor);

  const handleColorChange = (color: string) => {
    setActiveColor(color);
    // Auto-select the first size for the new color
    const defaultVariant = variants.find((v) => v.color === color);
    if (defaultVariant) {
      onSelect(defaultVariant);
    }
  };

  return (
    <div className="space-y-6">
      {/* Colors */}
      <div>
        <h4 className="text-xs font-bold text-primary uppercase tracking-widest mb-3 font-sans">
          Color: <span className="font-normal text-gray-500 normal-case">{activeColor}</span>
        </h4>
        <div className="flex flex-wrap gap-2.5">
          {uniqueColors.map((color) => {
            const isSelected = activeColor === color;
            const swatchBg = color.toLowerCase() === 'navy' ? '#1a1a2e' : color.toLowerCase();
            return (
              <button
                key={color}
                type="button"
                onClick={() => handleColorChange(color)}
                style={{ backgroundColor: swatchBg }}
                className={`w-9 h-9 rounded-full border relative transition-all duration-200 hover:scale-105 ${
                  isSelected ? 'ring-2 ring-accent ring-offset-2' : 'border-gray-200'
                }`}
                title={color}
              >
                {color === 'White' && (
                  <span className="absolute inset-0 rounded-full border border-gray-300" />
                )}
              </button>
            );
          })}
        </div>
      </div>

      {/* Sizes */}
      <div>
        <h4 className="text-xs font-bold text-primary uppercase tracking-widest mb-3 font-sans">
          Size: <span className="font-normal text-gray-500 normal-case">{selectedVariant?.size || 'Select size'}</span>
        </h4>
        <div className="flex flex-wrap gap-2">
          {sizesForColor.map((variant) => {
            const isSelected = selectedVariantId === variant.id;
            
            return (
              <button
                key={variant.id}
                type="button"
                onClick={() => onSelect(variant)}
                className={`px-4 py-2 text-xs font-semibold uppercase border transition-all duration-200 min-w-10 text-center ${
                  isSelected
                    ? 'bg-primary border-primary text-white'
                    : 'border-gray-200 text-gray-600 hover:border-primary hover:text-primary'
                }`}
              >
                {variant.size}
              </button>
            );
          })}
        </div>
      </div>
    </div>
  );
}
