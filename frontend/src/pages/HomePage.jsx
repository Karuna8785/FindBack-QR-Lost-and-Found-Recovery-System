import React, { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { QrCode, ShieldCheck, MessageSquare, CheckCircle2, Search } from 'lucide-react';

export default function HomePage() {
  const [qrInput, setQrInput] = useState('FB-9A4C-2026');
  const navigate = useNavigate();

  const handleQuickScan = (e) => {
    e.preventDefault();
    if (qrInput.trim()) {
      navigate(`/scan/${encodeURIComponent(qrInput.trim())}`);
    }
  };

  return (
    <div className="fb-container">
      <section className="fb-hero">
        <span className="fb-badge fb-badge-gold">Privacy-Protected QR Recovery</span>
        <h1 style={{ fontSize: '2.4rem', margin: '14px 0 10px', color: '#fff' }}>
          Recover Lost Belongings Without <span className="fb-text-gold">Exposing Your Phone</span>
        </h1>
        <p style={{ maxWidth: '700px', color: 'var(--fb-silver)', fontSize: '1.05rem', marginBottom: '24px' }}>
          Attach a unique FindBack QR tag to your keys, backpack, ID card, laptop, or luggage.
          Finders scan the code and message you through an encrypted anonymous relay.
        </p>

        <form onSubmit={handleQuickScan} style={{ display: 'flex', gap: '10px', maxWidth: '520px', flexWrap: 'wrap' }}>
          <input
            className="fb-input"
            style={{ flex: '1 1 240px' }}
            value={qrInput}
            onChange={(e) => setQrInput(e.target.value)}
            placeholder="Enter QR Token (e.g. FB-9A4C-2026)"
            aria-label="QR Token"
          />
          <button type="submit" className="fb-btn fb-btn-orange">
            <QrCode size={18} /> Simulate QR Scan
          </button>
          <Link to="/dashboard" className="fb-btn fb-btn-gold">
            Register Belonging
          </Link>
        </form>
      </section>

      <section className="fb-grid fb-grid-4">
        <div className="fb-card">
          <QrCode size={28} color="#D4AF37" />
          <h3 style={{ color: '#fff' }}>1. Generate QR Tag</h3>
          <p className="fb-text-silver">
            Register your item and download printable Gold & Black QR sticker labels.
          </p>
        </div>
        <div className="fb-card">
          <ShieldCheck size={28} color="#10B981" />
          <h3 style={{ color: '#fff' }}>2. Privacy Shield</h3>
          <p className="fb-text-silver">
            Your phone number and email are never shown. Phone numbers in chat are auto-redacted.
          </p>
        </div>
        <div className="fb-card">
          <MessageSquare size={28} color="#FF6B1A" />
          <h3 style={{ color: '#fff' }}>3. Anonymous Relay</h3>
          <p className="fb-text-silver">
            Finders message you directly via Finder-XXXX ↔ Owner-XXXX relay threads.
          </p>
        </div>
        <div className="fb-card">
          <CheckCircle2 size={28} color="#C0C5CE" />
          <h3 style={{ color: '#fff' }}>4. Verified Handover</h3>
          <p className="fb-text-silver">
            Verify ownership using secret identifiers and track recovery status end-to-end.
          </p>
        </div>
      </section>

      <section className="fb-card" style={{ marginTop: '28px', display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: '16px' }}>
        <div>
          <h3 style={{ margin: '0 0 4px', color: 'var(--fb-gold)' }}>Looking for a lost or found item?</h3>
          <p style={{ margin: 0, color: 'var(--fb-silver)' }}>
            Search active lost & found reports by category, campus zone, or location.
          </p>
        </div>
        <Link to="/reports" className="fb-btn fb-btn-green">
          <Search size={17} /> Browse Lost & Found Reports
        </Link>
      </section>
    </div>
  );
}
