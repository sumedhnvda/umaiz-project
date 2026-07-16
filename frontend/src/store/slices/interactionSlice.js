import { createSlice, createAsyncThunk } from '@reduxjs/toolkit';
import client from '../../api/client';

export const submitInteraction = createAsyncThunk(
  'interaction/submit',
  async (_, { getState }) => {
    const { interaction } = getState();
    const data = interaction.draft;
    
    if (interaction.activeInteractionId) {
        const response = await client.patch(`/interactions/${interaction.activeInteractionId}`, data);
        return response.data;
    } else {
        const response = await client.post('/interactions', data);
        return response.data;
    }
  }
);

const initialState = {
  draft: {
    hcp_id: null,
    interaction_type: '',
    topics_discussed: '',
    sentiment: null,
    outcomes: '',
    follow_up_actions: '',
    material_ids: [],
    samples: []
  },
  activeInteractionId: null,
  status: 'idle',
  error: null
};

const interactionSlice = createSlice({
  name: 'interaction',
  initialState,
  reducers: {
    updateField: (state, action) => {
      const { field, value } = action.payload;
      state.draft[field] = value;
    },
    setActiveId: (state, action) => {
        state.activeInteractionId = action.payload;
    },
    updateDraft: (state, action) => {
        state.draft = { ...state.draft, ...action.payload };
    },
    resetDraft: (state) => {
        state.draft = initialState.draft;
        state.activeInteractionId = null;
    }
  },
  extraReducers: (builder) => {
    builder
      .addCase(submitInteraction.pending, (state) => {
        state.status = 'loading';
      })
      .addCase(submitInteraction.fulfilled, (state, action) => {
        state.status = 'succeeded';
        state.activeInteractionId = action.payload.id;
      })
      .addCase(submitInteraction.rejected, (state, action) => {
        state.status = 'failed';
        state.error = action.error.message;
      });
  },
});

export const { updateField, setActiveId, updateDraft, resetDraft } = interactionSlice.actions;
export default interactionSlice.reducer;
