import React from 'react';
import { QRCodeSVG } from 'qrcode.react';
import { Printer } from 'lucide-react';

export default function PrintableQRLabel({ item }) {
  if (!item) return null;
  const scanUrl = `${window.location.origin}/scan/${item.qr_token}`;

  return (
    <div className="fb-printable-sheet">
      <div className="fb-text-gold" style={{ fontWeight: 800, fontSize: '1.2rem', letterSpacing: '1.5px' }}>
        FINDBACK • PRIVACY QR TAG
      </div>
      <p className="fb-text-green" style={{ fontSize: '0.8rem', fontWeight: 700, margin: '4px 0 14px' }}>
        SCAN TO RETURN SAFELY — OWNER PHONE HIDDEN
      </p>
      <div className="fb-qr-box">
        <QRCodeSVG value={scanUrl} size={180} bgColor="#D4AF37" fgColor="#0A0A0C" level="M" />
      </div>
      <h4 style={{ margin: '12px 0 4px', color: '#fff' }}>
        {item.name} ({item.category})
      </h4>
      <div className="fb-badge fb-badge-lost" style={{ marginBottom: '10px' }}>
        {item.qr_token}
      </div>
      <p style={{ fontSize: '0.78rem', color: 'var(--fb-silver)', margin: '0 0 14px' }}>
        Found this belonging? Scan the QR code or open {scanUrl} to message the owner anonymously.
      </p>
      <button
        type="button"
        className="fb-btn fb-btn-gold fb-no-print"
        onClick={() => window.print()}
      >
        <Printer size={16} /> Print Sticker Label
      </button>
    </div>
  );
}
