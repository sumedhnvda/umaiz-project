import React from 'react';
import { useSelector } from 'react-redux';
import ChatMessage from './ChatMessage';
import ChatInput from './ChatInput';

const ChatAssistant = () => {
    const messages = useSelector(state => state.chat.messages);

    return (
        <>
            <div style={{ padding: '1rem', borderBottom: '1px solid var(--border-color)' }}>
                <h3 style={{ margin: 0 }}>AI Assistant</h3>
            </div>
            <div className="chat-messages">
                {messages.length === 0 && (
                    <div style={{ color: 'var(--text-secondary)', textAlign: 'center', marginTop: '2rem' }}>
                        Type or dictate your interaction notes here...
                    </div>
                )}
                {messages.map((msg, index) => (
                    <ChatMessage key={index} message={msg} />
                ))}
            </div>
            <ChatInput />
        </>
    );
};

export default ChatAssistant;
