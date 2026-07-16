import { createSlice, createAsyncThunk } from '@reduxjs/toolkit';
import client from '../../api/client';
import { setActiveId, updateDraft } from './interactionSlice';

export const sendChatMessage = createAsyncThunk(
  'chat/send',
  async ({ sessionId, message }, { dispatch }) => {
    const response = await client.post('/chat', { session_id: sessionId, message });
    
    if (response.data.interaction_patch?.id) {
        dispatch(setActiveId(response.data.interaction_patch.id));
        dispatch(updateDraft(response.data.interaction_patch));
    }
    
    return response.data;
  }
);

const chatSlice = createSlice({
  name: 'chat',
  initialState: {
    sessionId: Math.random().toString(36).substring(7),
    messages: [],
    status: 'idle',
  },
  reducers: {
    addMessage: (state, action) => {
        state.messages.push(action.payload);
    }
  },
  extraReducers: (builder) => {
    builder
      .addCase(sendChatMessage.pending, (state) => {
        state.status = 'loading';
      })
      .addCase(sendChatMessage.fulfilled, (state, action) => {
        state.status = 'idle';
        state.messages.push({ role: 'assistant', content: action.payload.reply });
      })
      .addCase(sendChatMessage.rejected, (state) => {
        state.status = 'idle';
        state.messages.push({ role: 'assistant', content: "Sorry, there was an error processing your request." });
      });
  },
});

export const { addMessage } = chatSlice.actions;
export default chatSlice.reducer;
