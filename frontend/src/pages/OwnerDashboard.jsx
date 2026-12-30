import React, { useEffect, useState } from 'react';
import { PlusCircle, AlertTriangle, CheckCircle } from 'lucide-react';
import { api } from '../services/api';
import QRCodeCard from '../components/QRCodeCard';
import PrintableQRLabel from '../components/PrintableQRLabel';

export default function OwnerDashboard() {
  const [items, setItems] = useState([]);
  const [selectedPrintItem, setSelectedPrintItem] = useState(null);
  const [form, setForm] = useState({
    name: '',
    category: 'bag',
    brand_or_model: '',
    color: '',
    secret_identifier: '',
    last_known_location: '',
    description: '',
  });
  const [statusMsg, setStatusMsg] = useState('');

  const loadItems = async () => {
    const data = await api.listItems();
    setItems(data);
  };

  useEffect(() => {
    loadItems();
  }, []);

  const handleRegisterItem = async (e) => {
    e.preventDefault();
    setStatusMsg('');
    try {
      const created = await api.createItem(form);
      setItems([created, ...items]);
      setForm({
        name: '',
        category: 'bag',
        brand_or_model: '',
        color: '',
        secret_identifier: '',
        last_known_location: '',
        description: '',
      });
      setStatusMsg(`Registered '${created.name}' with QR Token ${created.qr_token}`);
    } catch (err) {
      setStatusMsg(err.message);
    }
  };

  const handleStatusChange = async (item, newStatus) => {
    try {
      const updated =
        newStatus === 'recovered'
          ? await api.recoverItem(item.id)
          : await api.updateItem(item.id, { status: newStatus });
      setItems(items.map((i) => (i.id === item.id ? updated : i)));
    } catch (err) {
      setStatusMsg(err.message);
    }
  };

  return (
    <div className="fb-container">
      <h1 className="fb-text-gold">My Protected Belongings & QR Labels</h1>
      {statusMsg && <div className="fb-badge fb-badge-gold" style={{ marginBottom: '16px' }}>{statusMsg}</div>}

      <div className="fb-grid fb-grid-2" style={{ marginBottom: '28px' }}>
        <form onSubmit={handleRegisterItem} className="fb-card">
          <h3 style={{ marginTop: 0, color: '#fff' }}>
            <PlusCircle size={18} style={{ verticalAlign: 'middle' }} /> Register Personal Belonging
          </h3>
          <div style={{ display: 'flex', flexDirection: 'column', gap: '10px' }}>
            <input
              className="fb-input"
              placeholder="Item Name (e.g. Student Laptop Backpack)"
              value={form.name}
              onChange={(e) => setForm({ ...form, name: e.target.value })}
              required
            />
            <select
              className="fb-select"
              value={form.category}
              onChange={(e) => setForm({ ...form, category: e.target.value })}
            >
              <option value="bag">Bag / Backpack</option>
              <option value="keys">Keys</option>
              <option value="id_card">ID Card</option>
              <option value="electronics">Electronics</option>
              <option value="umbrella">Umbrella</option>
              <option value="luggage">Luggage</option>
              <option value="wallet">Wallet</option>
              <option value="other">Other</option>
            </select>
            <input
              className="fb-input"
              placeholder="Brand / Model & Color"
              value={form.brand_or_model}
              onChange={(e) => setForm({ ...form, brand_or_model: e.target.value })}
            />
            <input
              className="fb-input"
              placeholder="Secret Verification Detail (e.g. Blue notebook inside)"
              value={form.secret_identifier}
              onChange={(e) => setForm({ ...form, secret_identifier: e.target.value })}
              required
            />
            <input
              className="fb-input"
              placeholder="Last Known Location"
              value={form.last_known_location}
              onChange={(e) => setForm({ ...form, last_known_location: e.target.value })}
            />
            <button type="submit" className="fb-btn fb-btn-gold">
              Generate Unique QR Tag
            </button>
          </div>
        </form>

        <div>
          {selectedPrintItem ? (
            <PrintableQRLabel item={selectedPrintItem} />
          ) : (
            <div className="fb-card" style={{ height: '100%', display: 'flex', alignItems: 'center', justifyContent: 'center', textAlign: 'center' }}>
              <p className="fb-text-silver">
                Select <strong>Printable Label</strong> on any registered item below to preview & print your Gold/Black QR sticker.
              </p>
            </div>
          )}
        </div>
      </div>

      <div className="fb-grid fb-grid-3">
        {items.map((item) => (
          <div key={item.id}>
            <QRCodeCard item={item} onPrint={setSelectedPrintItem} />
            <div style={{ display: 'flex', gap: '8px', marginTop: '10px' }}>
              <button
                type="button"
                className="fb-btn fb-btn-orange"
                style={{ flex: 1 }}
                onClick={() => handleStatusChange(item, 'lost')}
              >
                <AlertTriangle size={14} /> Mark Lost
              </button>
              <button
                type="button"
                className="fb-btn fb-btn-green"
                style={{ flex: 1 }}
                onClick={() => handleStatusChange(item, 'recovered')}
              >
                <CheckCircle size={14} /> Recovered
              </button>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
