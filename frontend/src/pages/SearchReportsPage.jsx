import React, { useEffect, useState } from 'react';
import { Search, Plus } from 'lucide-react';
import { api } from '../services/api';

export default function SearchReportsPage() {
  const [reports, setReports] = useState([]);
  const [filters, setFilters] = useState({ category: '', location: '', report_type: '', q: '' });
  const [form, setForm] = useState({
    report_type: 'lost',
    title: '',
    category: 'bag',
    location: '',
    zone: '',
    description: '',
  });
  const [notice, setNotice] = useState('');

  const loadReports = async (f = filters) => {
    const data = await api.listReports(f);
    setReports(data);
  };

  useEffect(() => {
    loadReports();
  }, []);

  const handleSearch = (e) => {
    e.preventDefault();
    loadReports(filters);
  };

  const handleCreateReport = async (e) => {
    e.preventDefault();
    setNotice('');
    try {
      const created = await api.createReport(form);
      setReports([created, ...reports]);
      setForm({ report_type: 'lost', title: '', category: 'bag', location: '', zone: '', description: '' });
      setNotice('Lost/Found report published successfully!');
    } catch (err) {
      setNotice(err.message);
    }
  };

  return (
    <div className="fb-container">
      <h1 className="fb-text-gold">Lost & Found Reports Directory</h1>

      <form onSubmit={handleSearch} className="fb-card" style={{ marginBottom: '24px' }}>
        <div className="fb-grid fb-grid-4">
          <input
            className="fb-input"
            placeholder="Keyword..."
            value={filters.q}
            onChange={(e) => setFilters({ ...filters, q: e.target.value })}
          />
          <select
            className="fb-select"
            value={filters.category}
            onChange={(e) => setFilters({ ...filters, category: e.target.value })}
          >
            <option value="">All Categories</option>
            <option value="bag">Bag</option>
            <option value="keys">Keys</option>
            <option value="id_card">ID Card</option>
            <option value="electronics">Electronics</option>
            <option value="umbrella">Umbrella</option>
            <option value="luggage">Luggage</option>
            <option value="wallet">Wallet</option>
          </select>
          <input
            className="fb-input"
            placeholder="Location (e.g. Library)"
            value={filters.location}
            onChange={(e) => setFilters({ ...filters, location: e.target.value })}
          />
          <button type="submit" className="fb-btn fb-btn-gold">
            <Search size={16} /> Search Reports
          </button>
        </div>
      </form>

      <div className="fb-grid fb-grid-2">
        <form onSubmit={handleCreateReport} className="fb-card">
          <h3 style={{ marginTop: 0, color: '#fff' }}>
            <Plus size={18} style={{ verticalAlign: 'middle' }} /> Report Lost or Found Item
          </h3>
          {notice && <div className="fb-badge fb-badge-gold" style={{ marginBottom: '10px' }}>{notice}</div>}
          <div style={{ display: 'flex', flexDirection: 'column', gap: '10px' }}>
            <select
              className="fb-select"
              value={form.report_type}
              onChange={(e) => setForm({ ...form, report_type: e.target.value })}
            >
              <option value="lost">Lost Item</option>
              <option value="found">Found Item</option>
            </select>
            <input
              className="fb-input"
              placeholder="Report Title"
              value={form.title}
              onChange={(e) => setForm({ ...form, title: e.target.value })}
              required
            />
            <select
              className="fb-select"
              value={form.category}
              onChange={(e) => setForm({ ...form, category: e.target.value })}
            >
              <option value="bag">Bag</option>
              <option value="keys">Keys</option>
              <option value="id_card">ID Card</option>
              <option value="electronics">Electronics</option>
              <option value="umbrella">Umbrella</option>
              <option value="luggage">Luggage</option>
              <option value="wallet">Wallet</option>
            </select>
            <input
              className="fb-input"
              placeholder="Location"
              value={form.location}
              onChange={(e) => setForm({ ...form, location: e.target.value })}
              required
            />
            <textarea
              className="fb-textarea"
              rows={3}
              placeholder="Description..."
              value={form.description}
              onChange={(e) => setForm({ ...form, description: e.target.value })}
            />
            <button type="submit" className="fb-btn fb-btn-orange">Submit Report</button>
          </div>
        </form>

        <div style={{ display: 'flex', flexDirection: 'column', gap: '14px' }}>
          {reports.map((r) => (
            <div key={r.id} className="fb-card">
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                <span className={`fb-badge ${r.report_type === 'lost' ? 'fb-badge-lost' : 'fb-badge-found'}`}>
                  {r.report_type}
                </span>
                <span className="fb-badge fb-badge-gold">{r.category}</span>
              </div>
              <h3 style={{ margin: '10px 0 4px', color: '#fff' }}>{r.title}</h3>
              <p className="fb-text-silver" style={{ margin: '0 0 6px' }}>{r.description}</p>
              <div style={{ fontSize: '0.82rem', color: 'var(--fb-silver-muted)' }}>
                📍 {r.location} • 📅 {r.incident_date} • Status: <strong>{r.status}</strong>
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
