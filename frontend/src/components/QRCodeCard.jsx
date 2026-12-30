import React from 'react';
import { QRCodeSVG } from 'qrcode.react';
import { Download, Printer } from 'lucide-react';

export default function QRCodeCard({ item, onPrint }) {
  const scanUrl = `${window.location.origin}/scan/${item.qr_token}`;

  return (
    <div className="fb-card fb-card-gold" style={{ textAlign: 'center' }}>
      <div className="fb-qr-box">
        <QRCodeSVG
          value={scanUrl}
          size={150}
          bgColor="#D4AF37"
          fgColor="#0A0A0C"
          level="M"
        />
      </div>
      <h3 style={{ margin: '12px 0 4px', color: 'var(--fb-silver-bright)' }}>{item.name}</h3>
      <div style={{ marginBottom: '10px' }}>
        <span className={`fb-badge fb-badge-${item.status}`}>{item.status}</span>{' '}
        <span className="fb-badge fb-badge-gold">{item.qr_token}</span>
      </div>
      <p style={{ color: 'var(--fb-silver-muted)', fontSize: '0.85rem', margin: '0 0 14px' }}>
        Category: {item.category} • Scans: {item.qr_scan_count}
      </p>
      <div style={{ display: 'flex', gap: '8px', justifyContent: 'center', flexWrap: 'wrap' }}>
        <a
          href={`/api/qr/${item.qr_token}/png`}
          className="fb-btn fb-btn-silver"
          download={`${item.qr_token}.png`}
        >
          <Download size={15} /> PNG
        </a>
        <button type="button" className="fb-btn fb-btn-gold" onClick={() => onPrint?.(item)}>
          <Printer size={15} /> Printable Label
        </button>
      </div>
    </div>
  );
}
