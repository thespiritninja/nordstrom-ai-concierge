import { createSlice, PayloadAction } from '@reduxjs/toolkit';
import { Customer } from '../types';

export interface AuthState {
  token: string | null;
  refreshToken: string | null;
  customer: Customer | null;
  isAuthenticated: boolean;
}

const initialAuthState: AuthState = {
  token: null,
  refreshToken: null,
  customer: null,
  isAuthenticated: false,
};

export const authSlice = createSlice({
  name: 'auth',
  initialState: initialAuthState,
  reducers: {
    setCredentials: (
      state,
      action: PayloadAction<{ token: string; refreshToken: string; customer: Customer }>
    ) => {
      state.token = action.payload.token;
      state.refreshToken = action.payload.refreshToken;
      state.customer = action.payload.customer;
      state.isAuthenticated = true;
    },
    logout: (state) => {
      state.token = null;
      state.refreshToken = null;
      state.customer = null;
      state.isAuthenticated = false;
    },
  },
});

export const { setCredentials, logout } = authSlice.actions;

export interface UiState {
  cartItemCount: number;
  toast: { message: string; type: 'success' | 'error' | 'info' } | null;
  isCartOpen: boolean;
}

const initialUiState: UiState = {
  cartItemCount: 0,
  toast: null,
  isCartOpen: false,
};

export const uiSlice = createSlice({
  name: 'ui',
  initialState: initialUiState,
  reducers: {
    setCartItemCount: (state, action: PayloadAction<number>) => {
      state.cartItemCount = action.payload;
    },
    showToast: (
      state,
      action: PayloadAction<{ message: string; type: 'success' | 'error' | 'info' }>
    ) => {
      state.toast = action.payload;
    },
    clearToast: (state) => {
      state.toast = null;
    },
    toggleCart: (state) => {
      state.isCartOpen = !state.isCartOpen;
    },
  },
});

export const { setCartItemCount, showToast, clearToast, toggleCart } = uiSlice.actions;
