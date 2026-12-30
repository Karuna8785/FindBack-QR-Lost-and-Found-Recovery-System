import React, { useEffect, useState } from 'react';
import { BarChart3 } from 'lucide-react';
import { api } from '../services/api';

export default function AnalyticsPage() {
  const [stats, setStats] = useState(null);

  useEffect(() => {
    api.getAnalytics().then(setStats);
  }, []);

  if (!stats) return <div className="fb-container">Loading analytics...</div>;

  return (
    <div className="fb-container">
      <h1 className="fb-text-gold">
        <BarChart3 size={24} style={{ verticalAlign: 'middle' }} /> Lost-Item & Recovery Analytics
      </h1>

      <div className="fb-grid fb-grid-4" style={{ marginBottom: '24px' }}>
        <div className="fb-stat-card">
          <div className="fb-text-silver">Total Protected Items</div>
          <div className="fb-stat-value">{stats.total_items}</div>
        </div>
        <div className="fb-stat-card" style={{ borderLeftColor: 'var(--fb-orange)' }}>
          <div className="fb-text-silver">Active Lost Items</div>
          <div className="fb-stat-value fb-text-orange">{stats.lost_items}</div>
        </div>
        <div className="fb-stat-card" style={{ borderLeftColor: 'var(--fb-green)' }}>
          <div className="fb-text-silver">Recovery Rate</div>
          <div className="fb-stat-value fb-text-green">{stats.recovery_rate_percent}%</div>
        </div>
        <div className="fb-stat-card" style={{ borderLeftColor: 'var(--fb-silver)' }}>
          <div className="fb-text-silver">Total QR Scans</div>
          <div className="fb-stat-value fb-text-silver">{stats.total_qr_scans}</div>
        </div>
      </div>

      <div className="fb-grid fb-grid-2">
        <div className="fb-card">
          <h3 style={{ marginTop: 0, color: '#fff' }}>Items by Category</h3>
          {Object.entries(stats.by_category).map(([cat, count]) => (
            <div key={cat} style={{ marginBottom: '10px' }}>
              <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: '0.9rem' }}>
                <span>{cat}</span>
                <strong className="fb-text-gold">{count}</strong>
              </div>
              <div style={{ height: '8px', background: '#262630', borderRadius: '999px', overflow: 'hidden' }}>
                <div
                  style={{
                    width: `${Math.min(100, (count / Math.max(stats.total_items, 1)) * 100)}%`,
                    height: '100%',
                    background: 'var(--fb-gold)',
                  }}
                />
              </div>
            </div>
          ))}
        </div>

        <div className="fb-card">
          <h3 style={{ marginTop: 0, color: '#fff' }}>Top Lost/Found Location Hotspots</h3>
          {stats.top_locations.map((loc) => (
            <div
              key={loc.location}
              style={{
                display: 'flex',
                justifyContent: 'space-between',
                padding: '10px 0',
                borderBottom: '1px solid var(--fb-border)',
              }}
            >
              <span>📍 {loc.location}</span>
              <span className="fb-badge fb-badge-lost">{loc.count} reports</span>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
