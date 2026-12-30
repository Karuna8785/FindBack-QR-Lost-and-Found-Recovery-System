import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { Lock, UserPlus } from 'lucide-react';
import { api } from '../services/api';
import { useAuth } from '../context/AuthContext';

export default function AuthPage() {
  const [mode, setMode] = useState('login');
  const [form, setForm] = useState({
    full_name: '',
    email: '',
    password: '',
    phone: '',
    role: 'owner',
    campus_or_city: '',
  });
  const [error, setError] = useState('');
  const { loginSession } = useAuth();
  const navigate = useNavigate();

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');
    try {
      const res =
        mode === 'login'
          ? await api.login({ email: form.email, password: form.password })
          : await api.register(form);
      loginSession(res.access_token, res.user);
      navigate('/dashboard');
    } catch (err) {
      setError(err.message);
    }
  };

  return (
    <div className="fb-container" style={{ maxWidth: '500px' }}>
      <div className="fb-card fb-card-gold">
        <div style={{ display: 'flex', gap: '10px', marginBottom: '20px' }}>
          <button
            type="button"
            className={`fb-btn ${mode === 'login' ? 'fb-btn-gold' : 'fb-btn-silver'}`}
            style={{ flex: 1 }}
            onClick={() => setMode('login')}
          >
            <Lock size={16} /> Login
          </button>
          <button
            type="button"
            className={`fb-btn ${mode === 'register' ? 'fb-btn-gold' : 'fb-btn-silver'}`}
            style={{ flex: 1 }}
            onClick={() => setMode('register')}
          >
            <UserPlus size={16} /> Register
          </button>
        </div>

        {error && (
          <div className="fb-badge fb-badge-lost" style={{ marginBottom: '14px', width: '100%' }}>
            {error}
          </div>
        )}

        <form onSubmit={handleSubmit} style={{ display: 'flex', flexDirection: 'column', gap: '12px' }}>
          {mode === 'register' && (
            <>
              <input
                className="fb-input"
                placeholder="Full Name"
                value={form.full_name}
                onChange={(e) => setForm({ ...form, full_name: e.target.value })}
                required
              />
              <select
                className="fb-select"
                value={form.role}
                onChange={(e) => setForm({ ...form, role: e.target.value })}
              >
                <option value="owner">Item Owner</option>
                <option value="finder">Finder</option>
                <option value="admin">Admin</option>
              </select>
              <input
                className="fb-input"
                placeholder="Phone (kept private & masked)"
                value={form.phone}
                onChange={(e) => setForm({ ...form, phone: e.target.value })}
              />
              <input
                className="fb-input"
                placeholder="Campus / City"
                value={form.campus_or_city}
                onChange={(e) => setForm({ ...form, campus_or_city: e.target.value })}
              />
            </>
          )}

          <input
            className="fb-input"
            type="email"
            placeholder="Email Address"
            value={form.email}
            onChange={(e) => setForm({ ...form, email: e.target.value })}
            required
          />
          <input
            className="fb-input"
            type="password"
            placeholder="Password (min 6 chars)"
            value={form.password}
            onChange={(e) => setForm({ ...form, password: e.target.value })}
            required
          />

          <button type="submit" className="fb-btn fb-btn-gold" style={{ marginTop: '6px' }}>
            {mode === 'login' ? 'Sign In to FindBack' : 'Create Protected Account'}
          </button>
        </form>
      </div>
    </div>
  );
}
