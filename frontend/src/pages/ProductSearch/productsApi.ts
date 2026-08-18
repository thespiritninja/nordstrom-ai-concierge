import { baseApi } from '../../app/baseApi';
import { Product, PaginatedProducts, ProductSearchParams, InventoryResponse } from '../../types';

export const productsApi = baseApi.injectEndpoints({
  endpoints: (builder) => ({
    searchProducts: builder.query<PaginatedProducts, ProductSearchParams>({
      query: (params) => {
        const queryParams = new URLSearchParams();
        if (params.query) queryParams.append('q', params.query);
        if (params.category) queryParams.append('category', params.category);
        if (params.brand) queryParams.append('brand', params.brand);
        if (params.color) queryParams.append('color', params.color);
        if (params.size) queryParams.append('size', params.size);
        if (params.minPrice !== undefined) queryParams.append('min_price', params.minPrice.toString());
        if (params.maxPrice !== undefined) queryParams.append('max_price', params.maxPrice.toString());
        if (params.page !== undefined) queryParams.append('page', params.page.toString());
        if (params.size_limit !== undefined) queryParams.append('page_size', params.size_limit.toString());
        
        return `/products/search?${queryParams.toString()}`;
      },
      providesTags: (result) =>
        result
          ? [
              ...result.items.map(({ id }) => ({ type: 'Product' as const, id })),
              { type: 'Product', id: 'LIST' },
            ]
          : [{ type: 'Product', id: 'LIST' }],
    }),
    getProductById: builder.query<Product, string>({
      query: (id) => `/products/${id}`,
      providesTags: (_result, _error, id) => [{ type: 'Product', id }],
    }),
    getVariantInventory: builder.query<InventoryResponse, string>({
      query: (variantId) => `/inventory/${variantId}`,
      providesTags: (_result, _error, variantId) => [{ type: 'Inventory', id: variantId }],
    }),
  }),
});

export const { useSearchProductsQuery, useGetProductByIdQuery, useGetVariantInventoryQuery } = productsApi;

