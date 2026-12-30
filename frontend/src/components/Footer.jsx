import React from 'react';
import { Shield } from 'lucide-react';

export default function Footer() {
  return (
    <footer
      className="fb-no-print"
      style={{
        borderTop: '1px solid var(--fb-border)',
        marginTop: '48px',
        padding: '24px 20px',
        textAlign: 'center',
        color: 'var(--fb-silver-muted)',
        fontSize: '0.88rem',
      }}
    >
      <div style={{ display: 'inline-flex', alignItems: 'center', gap: '8px', color: 'var(--fb-gold)' }}>
        <Shield size={16} />
        <strong>FindBack – Privacy-Protected QR Lost & Found Recovery System</strong>
      </div>
      <p style={{ margin: '6px 0 0' }}>
        Zero phone number exposure. Anonymous relay messaging & verified ownership handover.
      </p>
    </footer>
  );
}
