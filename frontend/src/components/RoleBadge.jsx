import React from 'react';

export default function RoleBadge({ role }) {
  const cls =
    role === 'admin'
      ? 'fb-badge-lost'
      : role === 'finder'
      ? 'fb-badge-found'
      : 'fb-badge-gold';
  return <span className={`fb-badge ${cls}`}>{role}</span>;
}
