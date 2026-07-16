import React from 'react';
import { useSelector, useDispatch } from 'react-redux';
import { updateField, submitInteraction } from '../../store/slices/interactionSlice';
import HcpSearchField from './HcpSearchField';
import SentimentPicker from './SentimentPicker';
import FollowUpSuggestions from './FollowUpSuggestions';
import MaterialsSamplesField from './MaterialsSamplesField';

const InteractionForm = () => {
    const dispatch = useDispatch();
    const draft = useSelector(state => state.interaction.draft);
    const activeInteractionId = useSelector(state => state.interaction.activeInteractionId);

    const handleChange = (e) => {
        const { name, value } = e.target;
        dispatch(updateField({ field: name, value }));
    };

    const handleSubmit = (e) => {
        e.preventDefault();
        dispatch(submitInteraction());
    };

    return (
        <form onSubmit={handleSubmit}>
            {activeInteractionId && <div style={{color: 'green', marginBottom: '10px'}}>Editing Interaction #{activeInteractionId}</div>}
            
            <HcpSearchField />

            <div className="input-group">
                <label>Topics Discussed</label>
                <textarea 
                    name="topics_discussed"
                    value={draft.topics_discussed || ''}
                    onChange={handleChange}
                    className="input-field"
                    rows="4"
                />
            </div>

            <MaterialsSamplesField />
            <SentimentPicker />

            <div className="input-group">
                <label>Outcomes</label>
                <textarea 
                    name="outcomes"
                    value={draft.outcomes || ''}
                    onChange={handleChange}
                    className="input-field"
                    rows="3"
                />
            </div>

            <div className="input-group">
                <label>Follow-up Actions</label>
                <FollowUpSuggestions />
                <textarea 
                    name="follow_up_actions"
                    value={draft.follow_up_actions || ''}
                    onChange={handleChange}
                    className="input-field"
                    rows="3"
                />
            </div>

            <button type="submit" className="btn-primary">
                {activeInteractionId ? 'Update Interaction' : 'Log Interaction'}
            </button>
        </form>
    );
};

export default InteractionForm;
