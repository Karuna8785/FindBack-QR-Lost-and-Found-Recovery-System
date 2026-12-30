import React, { useEffect, useState } from 'react';
import { ShieldAlert } from 'lucide-react';
import { api } from '../services/api';

export default function AdminDashboard() {
  const [users, setUsers] = useState([]);
  const [items, setItems] = useState([]);
  const [error, setError] = useState('');

  useEffect(() => {
    Promise.all([api.adminUsers(), api.adminItems()])
      .then(([u, i]) => {
        setUsers(u);
        setItems(i);
      })
      .catch((err) => setError(err.message));
  }, []);

  const handleToggle = async (id) => {
    const updated = await api.adminToggleUser(id);
    setUsers(users.map((u) => (u.id === id ? updated : u)));
  };

  return (
    <div className="fb-container">
      <h1 className="fb-text-gold">
        <ShieldAlert size={24} style={{ verticalAlign: 'middle' }} /> Admin Operations & Moderation
      </h1>
      {error && <div className="fb-badge fb-badge-lost">{error}</div>}

      <div className="fb-grid fb-grid-2" style={{ marginTop: '16px' }}>
        <div className="fb-card">
          <h3 style={{ marginTop: 0, color: '#fff' }}>Platform Users ({users.length})</h3>
          {users.map((u) => (
            <div
              key={u.id}
              style={{
                display: 'flex',
                justifyContent: 'space-between',
                alignItems: 'center',
                padding: '10px 0',
                borderBottom: '1px solid var(--fb-border)',
              }}
            >
              <div>
                <strong>{u.full_name}</strong> ({u.role})
                <div style={{ fontSize: '0.8rem', color: 'var(--fb-silver-muted)' }}>
                  {u.email} • {u.phone_masked || 'No phone'}
                </div>
              </div>
              <button
                type="button"
                className={`fb-btn ${u.is_active ? 'fb-btn-green' : 'fb-btn-orange'}`}
                onClick={() => handleToggle(u.id)}
              >
                {u.is_active ? 'Active' : 'Suspended'}
              </button>
            </div>
          ))}
        </div>

        <div className="fb-card">
          <h3 style={{ marginTop: 0, color: '#fff' }}>Registered QR Items ({items.length})</h3>
          {items.map((item) => (
            <div
              key={item.id}
              style={{
                display: 'flex',
                justifyContent: 'space-between',
                padding: '10px 0',
                borderBottom: '1px solid var(--fb-border)',
              }}
            >
              <div>
                <strong>{item.name}</strong>
                <div style={{ fontSize: '0.8rem', color: 'var(--fb-silver-muted)' }}>{item.qr_token}</div>
              </div>
              <span className={`fb-badge fb-badge-${item.status}`}>{item.status}</span>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
