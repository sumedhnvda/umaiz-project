import React, { useState, useEffect } from 'react';
import { useDispatch, useSelector } from 'react-redux';
import { updateField } from '../../store/slices/interactionSlice';
import client from '../../api/client';

const MaterialsSamplesField = () => {
    const dispatch = useDispatch();
    const draft = useSelector(state => state.interaction.draft);
    
    const [materials, setMaterials] = useState([]);
    const [samples, setSamples] = useState([]);
    
    useEffect(() => {
        client.get('/materials').then(res => setMaterials(res.data));
        client.get('/materials/samples').then(res => setSamples(res.data));
    }, []);

    const toggleMaterial = (id) => {
        const current = draft.material_ids || [];
        const updated = current.includes(id) ? current.filter(m => m !== id) : [...current, id];
        dispatch(updateField({ field: 'material_ids', value: updated }));
    };

    const toggleSample = (id) => {
        const current = draft.samples || [];
        const exists = current.find(s => s.sample_id === id);
        let updated;
        if (exists) {
            updated = current.filter(s => s.sample_id !== id);
        } else {
            updated = [...current, { sample_id: id, quantity: 1 }];
        }
        dispatch(updateField({ field: 'samples', value: updated }));
    };

    return (
        <div className="input-group">
            <label>Materials Shared</label>
            <div style={{ display: 'flex', flexWrap: 'wrap', gap: '8px', marginBottom: '10px' }}>
                {materials.map(m => (
                    <div 
                        key={m.id} 
                        onClick={() => toggleMaterial(m.id)}
                        style={{
                            padding: '4px 12px',
                            border: '1px solid #ccc',
                            borderRadius: '16px',
                            cursor: 'pointer',
                            backgroundColor: (draft.material_ids || []).includes(m.id) ? '#e0f2fe' : 'white',
                            borderColor: (draft.material_ids || []).includes(m.id) ? '#3b82f6' : '#ccc'
                        }}
                    >
                        {m.name}
                    </div>
                ))}
            </div>

            <label>Samples Given</label>
            <div style={{ display: 'flex', flexWrap: 'wrap', gap: '8px' }}>
                {samples.map(s => (
                    <div 
                        key={s.id} 
                        onClick={() => toggleSample(s.id)}
                        style={{
                            padding: '4px 12px',
                            border: '1px solid #ccc',
                            borderRadius: '16px',
                            cursor: 'pointer',
                            backgroundColor: (draft.samples || []).some(x => x.sample_id === s.id) ? '#e0f2fe' : 'white',
                            borderColor: (draft.samples || []).some(x => x.sample_id === s.id) ? '#3b82f6' : '#ccc'
                        }}
                    >
                        {s.name}
                    </div>
                ))}
            </div>
        </div>
    );
};

export default MaterialsSamplesField;
