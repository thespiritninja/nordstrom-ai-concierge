export interface Customer {
  id: string;
  email: string;
  first_name: string;
  last_name: string;
}

export interface CustomerPreference {
  style_preferences: string[];
  sizes: string[];
}

export interface ProductVariant {
  id: string;
  product_id: string;
  color: string;
  size: string;
  price: number;
  sku: string;
}

export interface Product {
  id: string;
  name: string;
  brand: string;
  description: string;
  price: number;
  rating: number;
  variants: ProductVariant[];
  categories: string[];
}

export interface ProductSummary {
  id: string;
  name: string;
  brand: string;
  price: number;
  rating: number;
  colors: string[];
}

export interface PaginatedProducts {
  items: ProductSummary[];
  total: number;
  page: number;
  size: number;
}

export interface ProductSearchParams {
  query?: string;
  category?: string;
  brand?: string;
  color?: string;
  size?: string;
  minPrice?: number;
  maxPrice?: number;
  page?: number;
  size_limit?: number;
}

export interface CartItem {
  id: string;
  variant_id: string;
  quantity: number;
  product_name: string;
  brand: string;
  color: string;
  size: string;
  price: number;
}

export interface Cart {
  id: string;
  customer_id: string;
  items: CartItem[];
  subtotal: number;
}

export interface OrderItem {
  id: string;
  variant_id: string;
  quantity: number;
  price: number;
}

export interface Order {
  id: string;
  customer_id: string;
  status: string;
  total: number;
  items: OrderItem[];
}

export interface InventoryResponse {
  variant_id: string;
  quantity_available: number;
}

export interface TokenResponse {
  access_token: string;
  refresh_token: string;
}

export interface LoginRequest {
  email: string;
  password?: string;
}

export interface RegisterRequest {
  email: string;
  password?: string;
  first_name: string;
  last_name: string;
}
