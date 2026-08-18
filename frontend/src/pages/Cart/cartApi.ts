import { baseApi } from '../../app/baseApi';
import { Cart } from '../../types';

export const cartApi = baseApi.injectEndpoints({
  endpoints: (builder) => ({
    getCart: builder.query<Cart, void>({
      query: () => '/cart',
      providesTags: ['Cart'],
    }),
    addToCart: builder.mutation<Cart, { variant_id: string; quantity: number }>({
      query: (body) => ({
        url: '/cart/items',
        method: 'POST',
        body,
      }),
      invalidatesTags: ['Cart', 'Inventory'],
    }),
    updateCartItem: builder.mutation<Cart, { item_id: string; quantity: number }>({
      query: ({ item_id, quantity }) => ({
        url: `/cart/items/${item_id}`,
        method: 'PATCH',
        body: { quantity },
      }),
      invalidatesTags: ['Cart', 'Inventory'],
    }),
    removeCartItem: builder.mutation<void, string>({
      query: (itemId) => ({
        url: `/cart/items/${itemId}`,
        method: 'DELETE',
      }),
      invalidatesTags: ['Cart', 'Inventory'],
    }),
    checkoutCart: builder.mutation<any, void>({
      query: () => ({
        url: '/orders/checkout',
        method: 'POST',
      }),
      invalidatesTags: ['Cart', 'Order', 'Inventory'],
    }),
  }),
});

export const {
  useGetCartQuery,
  useAddToCartMutation,
  useUpdateCartItemMutation,
  useRemoveCartItemMutation,
  useCheckoutCartMutation,
} = cartApi;
