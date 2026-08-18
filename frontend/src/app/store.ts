import { configureStore, combineReducers } from '@reduxjs/toolkit';
import { authSlice, uiSlice } from './appContextSlice';
import { baseApi } from './baseApi';

const rootReducer = combineReducers({
  auth: authSlice.reducer,
  ui: uiSlice.reducer,
  [baseApi.reducerPath]: baseApi.reducer,
});

const loadState = () => {
  try {
    const serializedState = localStorage.getItem('redux_state');
    if (serializedState === null) {
      return undefined;
    }
    return JSON.parse(serializedState);
  } catch (err) {
    return undefined;
  }
};

const saveState = (state: RootState) => {
  try {
    const serializedState = JSON.stringify({
      auth: state.auth,
    });
    localStorage.setItem('redux_state', serializedState);
  } catch {
    // ignore write errors
  }
};

const preloadedState = loadState();

export const store = configureStore({
  reducer: rootReducer,
  preloadedState,
  middleware: (getDefaultMiddleware) =>
    getDefaultMiddleware().concat(baseApi.middleware),
});

store.subscribe(() => {
  saveState(store.getState());
});

export type RootState = ReturnType<typeof rootReducer>;
export type AppDispatch = typeof store.dispatch;
