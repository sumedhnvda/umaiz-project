import React, { useState } from 'react';
import { useDispatch, useSelector } from 'react-redux';
import { sendChatMessage, addMessage } from '../../store/slices/chatSlice';

const ChatInput = () => {
    const [text, setText] = useState('');
    const dispatch = useDispatch();
    const sessionId = useSelector(state => state.chat.sessionId);
    const status = useSelector(state => state.chat.status);

    const handleSend = (e) => {
        e.preventDefault();
        if (!text.trim()) return;

        dispatch(addMessage({ role: 'user', content: text }));
        dispatch(sendChatMessage({ sessionId, message: text }));
        setText('');
    };

    return (
        <form onSubmit={handleSend} className="chat-input-area">
            <input 
                type="text" 
                className="input-field"
                placeholder="Describe the interaction..."
                value={text}
                onChange={(e) => setText(e.target.value)}
                disabled={status === 'loading'}
            />
            <button 
                type="submit" 
                className="btn-primary"
                disabled={status === 'loading'}
            >
                {status === 'loading' ? '...' : 'Send'}
            </button>
        </form>
    );
};

export default ChatInput;
