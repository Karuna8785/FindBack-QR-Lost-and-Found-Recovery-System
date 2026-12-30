import React from 'react';

export default function StatusTimeline({ events = [] }) {
  if (!events.length) {
    return <p className="fb-text-silver">No recovery timeline events recorded yet.</p>;
  }
  return (
    <div className="fb-timeline">
      {events.map((ev) => (
        <div key={ev.id} className="fb-timeline-step">
          <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: '0.8rem' }}>
            <strong className="fb-text-gold">{ev.event_type}</strong>
            <span className="fb-text-silver">{ev.actor_role}</span>
          </div>
          <div style={{ fontSize: '0.85rem', color: '#fff', marginTop: '4px' }}>{ev.details}</div>
        </div>
      ))}
    </div>
  );
}
