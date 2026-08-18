import React from 'react';
import { ProductSearchParams } from '../../types';
import { X, ChevronDown, ChevronUp } from 'lucide-react';

interface FilterPanelProps {
  filters: ProductSearchParams;
  onChange: (filters: ProductSearchParams) => void;
}

const CATEGORIES = ['Women', 'Men', 'Beauty', 'Home', 'Kids'];
const BRANDS = [
  '1.STATE',
  'AllSaints',
  'BOSS',
  'BP.',
  'Caslon',
  'Cole Haan',
  'Free People',
  'Halogen',
  'John W. Nordstrom',
  'Kate Spade',
  'Lewit',
  'Nordstrom Collection',
  "Nordstrom Men's Shop",
  'Steve Madden',
  'Ted Baker',
  'Topshop',
  'Treasure & Bond',
  'Vince Camuto',
  'Zella',
];
const COLORS = [
  { name: 'Navy', hex: '#1a1a2e' },
  { name: 'Gray', hex: '#808080' },
  { name: 'Black', hex: '#000000' },
  { name: 'White', hex: '#ffffff' },
  { name: 'Pink', hex: '#ffc0cb' },
  { name: 'Red', hex: '#ff0000' },
  { name: 'Blue', hex: '#0000ff' },
  { name: 'Beige', hex: '#f5f5dc' },
  { name: 'Olive', hex: '#808000' },
];
const SIZES = ['XS', 'S', 'M', 'L', 'XL', 'XXL', '6', '7', '8', '9', '10', '32', '34', '36'];

export default function FilterPanel({ filters, onChange }: FilterPanelProps) {
  const [collapsedSections, setCollapsedSections] = React.useState<Record<string, boolean>>({});

  const toggleSection = (section: string) => {
    setCollapsedSections((prev) => ({ ...prev, [section]: !prev[section] }));
  };

  const handleFilterSelect = (key: keyof ProductSearchParams, value: any) => {
    if (filters[key] === value) {
      // Toggle off
      const newFilters = { ...filters };
      delete newFilters[key];
      onChange({ ...newFilters, page: 1 });
    } else {
      onChange({ ...filters, [key]: value, page: 1 });
    }
  };

  const handlePriceChange = (key: 'minPrice' | 'maxPrice', val: string) => {
    const numVal = val ? parseFloat(val) : undefined;
    onChange({ ...filters, [key]: numVal, page: 1 });
  };

  const clearAll = () => {
    onChange({ query: filters.query, page: 1 });
  };

  const isFiltered =
    filters.category ||
    filters.brand ||
    filters.color ||
    filters.size ||
    filters.minPrice !== undefined ||
    filters.maxPrice !== undefined;

  const renderSectionHeader = (title: string, id: string) => {
    const isCollapsed = collapsedSections[id];
    return (
      <button
        onClick={() => toggleSection(id)}
        className="w-full flex items-center justify-between py-3 text-left font-serif text-sm font-semibold uppercase tracking-wider text-primary border-b border-gray-150"
      >
        <span>{title}</span>
        {isCollapsed ? <ChevronDown className="w-4 h-4" /> : <ChevronUp className="w-4 h-4" />}
      </button>
    );
  };

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex items-center justify-between pb-4 border-b border-gray-200">
        <h2 className="font-serif text-lg font-bold text-primary tracking-wide">FILTERS</h2>
        {isFiltered && (
          <button
            onClick={clearAll}
            className="flex items-center text-xs font-semibold text-accent hover:text-primary transition-colors duration-200 uppercase tracking-wider"
          >
            Clear All <X className="w-3.5 h-3.5 ml-1" />
          </button>
        )}
      </div>

      {/* Categories */}
      <div>
        {renderSectionHeader('Category', 'category')}
        {!collapsedSections['category'] && (
          <div className="pt-3 space-y-2">
            {CATEGORIES.map((cat) => (
              <button
                key={cat}
                onClick={() => handleFilterSelect('category', cat)}
                className={`w-full text-left text-sm font-sans py-1 transition-colors ${
                  filters.category === cat
                    ? 'font-bold text-accent'
                    : 'text-gray-600 hover:text-primary'
                }`}
              >
                {cat}
              </button>
            ))}
          </div>
        )}
      </div>

      {/* Brands */}
      <div>
        {renderSectionHeader('Brand', 'brand')}
        {!collapsedSections['brand'] && (
          <div className="pt-3 space-y-2 max-h-60 overflow-y-auto pr-2 custom-scrollbar">
            {BRANDS.map((brand) => (
              <button
                key={brand}
                onClick={() => handleFilterSelect('brand', brand)}
                className={`w-full text-left text-sm font-sans py-1 transition-colors ${
                  filters.brand === brand
                    ? 'font-bold text-accent'
                    : 'text-gray-600 hover:text-primary'
                }`}
              >
                {brand}
              </button>
            ))}
          </div>
        )}
      </div>

      {/* Colors */}
      <div>
        {renderSectionHeader('Color', 'color')}
        {!collapsedSections['color'] && (
          <div className="pt-4 grid grid-cols-5 gap-2">
            {COLORS.map((col) => {
              const isSelected = filters.color === col.name;
              return (
                <button
                  key={col.name}
                  onClick={() => handleFilterSelect('color', col.name)}
                  style={{ backgroundColor: col.hex }}
                  className={`w-8 h-8 rounded-full border shadow-sm relative transition-all duration-200 hover:scale-105 ${
                    isSelected ? 'ring-2 ring-accent ring-offset-2' : 'border-gray-200'
                  }`}
                  title={col.name}
                >
                  {col.name === 'White' && (
                    <span className="absolute inset-0 rounded-full border border-gray-300" />
                  )}
                </button>
              );
            })}
          </div>
        )}
      </div>

      {/* Sizes */}
      <div>
        {renderSectionHeader('Size', 'size')}
        {!collapsedSections['size'] && (
          <div className="pt-4 grid grid-cols-4 gap-2">
            {SIZES.map((size) => {
              const isSelected = filters.size === size;
              return (
                <button
                  key={size}
                  onClick={() => handleFilterSelect('size', size)}
                  className={`py-2 text-xs font-semibold border transition-all duration-200 ${
                    isSelected
                      ? 'bg-primary border-primary text-white'
                      : 'border-gray-200 text-gray-600 hover:border-primary hover:text-primary'
                  }`}
                >
                  {size}
                </button>
              );
            })}
          </div>
        )}
      </div>

      {/* Price Range */}
      <div>
        {renderSectionHeader('Price Range', 'price')}
        {!collapsedSections['price'] && (
          <div className="pt-4 flex items-center space-x-2">
            <input
              type="number"
              placeholder="Min"
              value={filters.minPrice !== undefined ? filters.minPrice : ''}
              onChange={(e) => handlePriceChange('minPrice', e.target.value)}
              className="w-full border border-gray-200 bg-white px-2 py-1.5 text-sm focus:outline-none focus:border-accent text-center"
            />
            <span className="text-gray-400 text-sm">—</span>
            <input
              type="number"
              placeholder="Max"
              value={filters.maxPrice !== undefined ? filters.maxPrice : ''}
              onChange={(e) => handlePriceChange('maxPrice', e.target.value)}
              className="w-full border border-gray-200 bg-white px-2 py-1.5 text-sm focus:outline-none focus:border-accent text-center"
            />
          </div>
        )}
      </div>
    </div>
  );
}
