import React, { useState, useEffect } from 'react';
import { useDispatch, useSelector } from 'react-redux';
import { searchHcps } from '../../store/slices/hcpSlice';
import { updateField } from '../../store/slices/interactionSlice';
import client from '../../api/client';

const HcpSearchField = () => {
    const dispatch = useDispatch();
    const [query, setQuery] = useState('');
    const results = useSelector(state => state.hcp.results);
    const draft = useSelector(state => state.interaction.draft);
    
    useEffect(() => {
        const timeoutId = setTimeout(() => {
            if (query && !draft.hcp_id) {
                dispatch(searchHcps(query));
            }
        }, 300);
        return () => clearTimeout(timeoutId);
    }, [query, dispatch, draft.hcp_id]);

    useEffect(() => {
        if (draft.hcp_id) {
            client.get(`/hcps`).then(res => {
                const hcp = res.data.find(h => h.id === draft.hcp_id);
                if (hcp && query !== hcp.name) {
                    setQuery(hcp.name);
                }
            });
        }
    }, [draft.hcp_id]);

    const handleSelect = (id, name) => {
        dispatch(updateField({ field: 'hcp_id', value: id }));
        setQuery(name);
    };

    return (
        <div className="input-group" style={{ position: 'relative' }}>
            <label>Healthcare Professional</label>
            <input 
                type="text"
                className="input-field"
                value={query}
                onChange={(e) => setQuery(e.target.value)}
                placeholder="Search HCP by name or specialty..."
            />
            {query && !draft.hcp_id && results.length > 0 && (
                <div style={{ position: 'absolute', top: '100%', left: 0, right: 0, backgroundColor: 'white', border: '1px solid #ccc', zIndex: 10, maxHeight: '200px', overflowY: 'auto' }}>
                    {results.map(hcp => (
                        <div 
                            key={hcp.id} 
                            style={{ padding: '8px', cursor: 'pointer', borderBottom: '1px solid #eee' }}
                            onClick={() => handleSelect(hcp.id, hcp.name)}
                        >
                            {hcp.name} - {hcp.specialty}
                        </div>
                    ))}
                </div>
            )}
        </div>
    );
};

export default HcpSearchField;
