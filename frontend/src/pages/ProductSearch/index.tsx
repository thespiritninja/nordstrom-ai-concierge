import React, { useEffect } from 'react';
import { useSearchParams } from 'react-router-dom';
import { useSearchProductsQuery } from './productsApi';
import FilterPanel from '../../components/Products/FilterPanel';
import ProductGrid from '../../components/Products/ProductGrid';
import { ProductSearchParams } from '../../types';
import Button from '../../components/Common/Button';
import { Search } from 'lucide-react';

export default function ProductSearchPage() {
  const [searchParams, setSearchParams] = useSearchParams();

  // Extract params from URL
  const query = searchParams.get('q') || '';
  const category = searchParams.get('category') || '';
  const brand = searchParams.get('brand') || '';
  const color = searchParams.get('color') || '';
  const size = searchParams.get('size') || '';
  const minPrice = searchParams.get('min_price') ? Number(searchParams.get('min_price')) : undefined;
  const maxPrice = searchParams.get('max_price') ? Number(searchParams.get('max_price')) : undefined;
  const page = searchParams.get('page') ? Number(searchParams.get('page')) : 1;
  const size_limit = 24;

  const filterParams: ProductSearchParams = {
    query,
    category,
    brand,
    color,
    size,
    minPrice,
    maxPrice,
    page,
    size_limit,
  };

  const { data, isLoading, isFetching } = useSearchProductsQuery(filterParams);

  const handleFilterChange = (newFilters: ProductSearchParams) => {
    const params = new URLSearchParams();
    if (newFilters.query) params.set('q', newFilters.query);
    if (newFilters.category) params.set('category', newFilters.category);
    if (newFilters.brand) params.set('brand', newFilters.brand);
    if (newFilters.color) params.set('color', newFilters.color);
    if (newFilters.size) params.set('size', newFilters.size);
    if (newFilters.minPrice !== undefined) params.set('min_price', newFilters.minPrice.toString());
    if (newFilters.maxPrice !== undefined) params.set('max_price', newFilters.maxPrice.toString());
    if (newFilters.page !== undefined) params.set('page', newFilters.page.toString());
    setSearchParams(params);
  };

  const [searchInput, setSearchInput] = React.useState(query);

  useEffect(() => {
    setSearchInput(query);
  }, [query]);

  const handleSearchSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    handleFilterChange({ ...filterParams, query: searchInput, page: 1 });
  };

  const handlePageChange = (newPage: number) => {
    handleFilterChange({ ...filterParams, page: newPage });
  };

  const totalPages = data ? Math.ceil(data.total / size_limit) : 0;

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      {/* Search Header Banner */}
      <div className="relative bg-primary text-white p-8 md:p-12 mb-8 shadow-sm flex flex-col md:flex-row items-center justify-between gap-6 overflow-hidden">
        <div className="z-10 max-w-lg">
          <h1 className="font-serif text-3xl md:text-4xl font-bold mb-2 tracking-tight">
            Discover Your Style
          </h1>
          <p className="text-gray-400 text-sm font-light leading-relaxed">
            Browse Nordstrom's curated collections, tailor your preferences, and build the perfect look.
          </p>
        </div>
        
        {/* Banner Search Input */}
        <form onSubmit={handleSearchSubmit} className="w-full md:max-w-md relative z-10">
          <div className="flex gap-2">
            <div className="relative flex-grow">
              <input
                type="text"
                placeholder="What are you looking for?"
                value={searchInput}
                onChange={(e) => setSearchInput(e.target.value)}
                className="w-full bg-white text-primary placeholder-gray-500 text-sm px-4 py-2.5 pl-10 focus:outline-none focus:ring-1 focus:ring-accent rounded-sm border border-gray-300"
              />
              <Search className="absolute left-3 top-3 w-4 h-4 text-gray-500" />
            </div>
            <Button type="submit" variant="accent">
              Search
            </Button>
          </div>
        </form>
        {/* Background decorative visual */}
        <div className="absolute right-0 top-0 w-96 h-96 bg-accent/5 rounded-full filter blur-3xl translate-x-1/3 -translate-y-1/3 pointer-events-none" />
      </div>

      {/* Main Grid Layout */}
      <div className="flex flex-col lg:flex-row gap-8">
        {/* Left Filters Sidebar */}
        <aside className="w-full lg:w-64 flex-shrink-0">
          <div className="sticky top-20 bg-white p-6 border border-gray-150 rounded-sm">
            <FilterPanel filters={filterParams} onChange={handleFilterChange} />
          </div>
        </aside>

        {/* Right Product Listings */}
        <div className="flex-grow">
          <div className="flex items-center justify-between mb-6">
            <div className="text-sm text-gray-500 font-sans">
              {isLoading ? (
                <span>Loading products...</span>
              ) : (
                <span>
                  Showing <span className="font-semibold text-primary">{data?.items.length || 0}</span> of{' '}
                  <span className="font-semibold text-primary">{data?.total || 0}</span> products
                </span>
              )}
            </div>
          </div>

          <ProductGrid products={data?.items || []} isLoading={isLoading || isFetching} />

          {/* Pagination Controls */}
          {totalPages > 1 && (
            <div className="flex justify-center items-center space-x-6 mt-12 pt-6 border-t border-gray-150">
              <Button
                variant="secondary"
                size="sm"
                disabled={page <= 1 || isLoading || isFetching}
                onClick={() => handlePageChange(page - 1)}
              >
                Previous
              </Button>
              <span className="text-xs font-semibold text-primary uppercase tracking-wider font-sans">
                Page {page} of {totalPages}
              </span>
              <Button
                variant="secondary"
                size="sm"
                disabled={page >= totalPages || isLoading || isFetching}
                onClick={() => handlePageChange(page + 1)}
              >
                Next
              </Button>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
