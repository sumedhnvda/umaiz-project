import { createSlice, createAsyncThunk } from '@reduxjs/toolkit';
import client from '../../api/client';

export const searchHcps = createAsyncThunk(
  'hcp/search',
  async (query) => {
    const response = await client.get(`/hcps?query=${query}`);
    return response.data;
  }
);

const hcpSlice = createSlice({
  name: 'hcp',
  initialState: {
    results: [],
    status: 'idle',
    error: null
  },
  reducers: {},
  extraReducers: (builder) => {
    builder
      .addCase(searchHcps.pending, (state) => {
        state.status = 'loading';
      })
      .addCase(searchHcps.fulfilled, (state, action) => {
        state.status = 'succeeded';
        state.results = action.payload;
      })
      .addCase(searchHcps.rejected, (state, action) => {
        state.status = 'failed';
        state.error = action.error.message;
      });
  },
});

export default hcpSlice.reducer;