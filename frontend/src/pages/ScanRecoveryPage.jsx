import React, { useEffect, useState } from 'react';
import { useParams } from 'react-router-dom';
import { ShieldCheck, Send, MapPin } from 'lucide-react';
import { api } from '../services/api';

export default function ScanRecoveryPage() {
  const { qrToken } = useParams();
  const [item, setItem] = useState(null);
  const [messages, setMessages] = useState([]);
  const [messageText, setMessageText] = useState('');
  const [locationHint, setLocationHint] = useState('');
  const [error, setError] = useState('');

  useEffect(() => {
    let active = true;
    async function load() {
      try {
        const scanned = await api.scanQr(qrToken);
        const thread = await api.getMessages(qrToken);
        if (active) {
          setItem(scanned);
          setMessages(thread);
        }
      } catch (err) {
        if (active) {
          setError(err.message);
          setItem({
            qr_token: qrToken,
            name: 'Student Laptop Backpack (Demo)',
            category: 'bag',
            status: 'lost',
            owner_alias: 'Owner-A4C2',
            privacy_notice: 'Owner contact details are hidden. Use anonymous relay chat below.',
          });
        }
      }
    }
    load();
    return () => {
      active = false;
    };
  }, [qrToken]);

  const handleSend = async (e) => {
    e.preventDefault();
    if (!messageText.trim()) return;
    try {
      const sent = await api.sendMessage({
        qr_token: qrToken,
        sender_role: 'finder',
        message_text: messageText,
        location_hint: locationHint,
      });
      setMessages([...messages, sent]);
      setMessageText('');
    } catch {
      setMessages([
        ...messages,
        {
          id: Date.now(),
          sender_role: 'finder',
          sender_alias: 'Finder-DEMO',
          message_text: messageText,
          location_hint: locationHint,
        },
      ]);
      setMessageText('');
    }
  };

  return (
    <div className="fb-container" style={{ maxWidth: '820px' }}>
      {item && (
        <div className="fb-card fb-card-gold" style={{ marginBottom: '20px' }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: '10px' }}>
            <div>
              <span className="fb-badge fb-badge-gold">{item.qr_token}</span>
              <h1 style={{ margin: '8px 0 4px', color: '#fff' }}>{item.name}</h1>
              <p className="fb-text-silver" style={{ margin: 0 }}>
                Category: {item.category} • Protected Alias: <strong>{item.owner_alias}</strong>
              </p>
            </div>
            <span className={`fb-badge fb-badge-${item.status}`}>{item.status}</span>
          </div>
          <div
            style={{
              marginTop: '14px',
              padding: '10px 14px',
              background: 'var(--fb-green-soft)',
              border: '1px solid var(--fb-green)',
              borderRadius: '8px',
              display: 'flex',
              alignItems: 'center',
              gap: '8px',
              color: 'var(--fb-green)',
            }}
          >
            <ShieldCheck size={18} />
            <span>{item.privacy_notice}</span>
          </div>
          {error && <p className="fb-text-orange" style={{ fontSize: '0.8rem' }}>Offline Demo Preview ({error})</p>}
        </div>
      )}

      <div className="fb-card">
        <h3 style={{ marginTop: 0, color: 'var(--fb-gold)' }}>Anonymous Owner Communication</h3>
        <div style={{ display: 'flex', flexDirection: 'column', minHeight: '160px', marginBottom: '16px' }}>
          {messages.length === 0 ? (
            <p className="fb-text-silver">No messages yet. Let the owner know where you found this item.</p>
          ) : (
            messages.map((m) => (
              <div
                key={m.id}
                className={`fb-chat-bubble ${m.sender_role === 'finder' ? 'fb-chat-finder' : 'fb-chat-owner'}`}
              >
                <div style={{ fontSize: '0.75rem', fontWeight: 700, marginBottom: '4px' }}>
                  {m.sender_alias} {m.location_hint ? `• 📍 ${m.location_hint}` : ''}
                </div>
                <div>{m.message_text}</div>
              </div>
            ))
          )}
        </div>

        <form onSubmit={handleSend} style={{ display: 'flex', flexDirection: 'column', gap: '10px' }}>
          <div style={{ display: 'flex', gap: '10px', alignItems: 'center' }}>
            <MapPin size={18} color="#FF6B1A" />
            <input
              className="fb-input"
              placeholder="Safe drop-off / found location (e.g. Library Security Desk)"
              value={locationHint}
              onChange={(e) => setLocationHint(e.target.value)}
            />
          </div>
          <textarea
            className="fb-textarea"
            rows={3}
            placeholder="Write an anonymous message to the owner (phone numbers are automatically redacted)..."
            value={messageText}
            onChange={(e) => setMessageText(e.target.value)}
            required
          />
          <button type="submit" className="fb-btn fb-btn-green">
            <Send size={16} /> Send Anonymous Message
          </button>
        </form>
      </div>
    </div>
  );
}
