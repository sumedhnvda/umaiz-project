import React from 'react';
import { useDispatch, useSelector } from 'react-redux';
import { updateField } from '../../store/slices/interactionSlice';

const SentimentPicker = () => {
    const dispatch = useDispatch();
    const sentiment = useSelector(state => state.interaction.draft.sentiment);

    const options = ['positive', 'neutral', 'negative'];

    return (
        <div className="input-group">
            <label>Sentiment</label>
            <div style={{ display: 'flex', gap: '1rem' }}>
                {options.map(opt => (
                    <label key={opt} style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', textTransform: 'capitalize', fontWeight: 'normal', color: 'var(--text-primary)' }}>
                        <input 
                            type="radio" 
                            name="sentiment" 
                            value={opt} 
                            checked={sentiment === opt}
                            onChange={(e) => dispatch(updateField({ field: 'sentiment', value: e.target.value }))}
                        />
                        {opt}
                    </label>
                ))}
            </div>
        </div>
    );
};

export default SentimentPicker;
