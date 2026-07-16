import React from 'react';
import InteractionForm from './InteractionForm/InteractionForm';
import ChatAssistant from './ChatAssistant/ChatAssistant';

const LogInteractionScreen = () => {
    return (
        <div className="screen-layout">
            <div className="form-pane">
                <h2>Log Interaction</h2>
                <InteractionForm />
            </div>
            <div className="chat-pane">
                <ChatAssistant />
            </div>
        </div>
    );
};

export default LogInteractionScreen;
