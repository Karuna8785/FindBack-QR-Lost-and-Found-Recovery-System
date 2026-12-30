import React, { useEffect, useState } from 'react';
import { ShieldCheck, Check, X } from 'lucide-react';
import { api } from '../services/api';

export default function VerificationPage() {
  const [claims, setClaims] = useState([]);
  const [form, setForm] = useState({ qr_token: 'FB-9A4C-2026', submitted_answer: '', proof_notes: '' });
  const [msg, setMsg] = useState('');

  useEffect(() => {
    api.listClaims().then(setClaims).catch(() => setClaims([]));
  }, []);

  const handleSubmitClaim = async (e) => {
    e.preventDefault();
    setMsg('');
    try {
      const created = await api.submitClaim(form);
      setClaims([created, ...claims]);
      setForm({ ...form, submitted_answer: '', proof_notes: '' });
      setMsg(`Claim submitted! Secret Match Score: ${created.match_score}%`);
    } catch (err) {
      setMsg(err.message);
    }
  };

  const handleDecision = async (id, decision) => {
    try {
      const updated = await api.reviewClaim(id, { decision });
      setClaims(claims.map((c) => (c.id === id ? updated : c)));
    } catch (err) {
      setMsg(err.message);
    }
  };

  return (
    <div className="fb-container">
      <h1 className="fb-text-gold">Ownership Verification & Handover</h1>
      {msg && <div className="fb-badge fb-badge-gold" style={{ marginBottom: '14px' }}>{msg}</div>}

      <div className="fb-grid fb-grid-2">
        <form onSubmit={handleSubmitClaim} className="fb-card">
          <h3 style={{ marginTop: 0, color: '#fff' }}>
            <ShieldCheck size={18} color="#10B981" style={{ verticalAlign: 'middle' }} /> Verify Ownership
          </h3>
          <div style={{ display: 'flex', flexDirection: 'column', gap: '10px' }}>
            <input
              className="fb-input"
              placeholder="QR Token (e.g. FB-9A4C-2026)"
              value={form.qr_token}
              onChange={(e) => setForm({ ...form, qr_token: e.target.value })}
              required
            />
            <input
              className="fb-input"
              placeholder="Secret Identifier Answer (e.g. Blue physics notebook inside)"
              value={form.submitted_answer}
              onChange={(e) => setForm({ ...form, submitted_answer: e.target.value })}
              required
            />
            <textarea
              className="fb-textarea"
              rows={3}
              placeholder="Additional proof notes..."
              value={form.proof_notes}
              onChange={(e) => setForm({ ...form, proof_notes: e.target.value })}
            />
            <button type="submit" className="fb-btn fb-btn-gold">Submit Verification Claim</button>
          </div>
        </form>

        <div style={{ display: 'flex', flexDirection: 'column', gap: '12px' }}>
          {claims.length === 0 ? (
            <div className="fb-card">
              <p className="fb-text-silver">Sign in and submit a claim to verify item ownership.</p>
            </div>
          ) : (
            claims.map((c) => (
              <div key={c.id} className="fb-card">
                <div style={{ display: 'flex', justifyContent: 'space-between' }}>
                  <span className="fb-badge fb-badge-gold">Match: {c.match_score}%</span>
                  <span className={`fb-badge ${c.status === 'approved' ? 'fb-badge-found' : 'fb-badge-lost'}`}>
                    {c.status}
                  </span>
                </div>
                <p style={{ margin: '10px 0 4px', color: '#fff' }}>Answer: {c.submitted_answer}</p>
                {c.status === 'pending' && (
                  <div style={{ display: 'flex', gap: '8px', marginTop: '10px' }}>
                    <button type="button" className="fb-btn fb-btn-green" onClick={() => handleDecision(c.id, 'approved')}>
                      <Check size={14} /> Approve
                    </button>
                    <button type="button" className="fb-btn fb-btn-orange" onClick={() => handleDecision(c.id, 'rejected')}>
                      <X size={14} /> Reject
                    </button>
                  </div>
                )}
              </div>
            ))
          )}
        </div>
      </div>
    </div>
  );
}
