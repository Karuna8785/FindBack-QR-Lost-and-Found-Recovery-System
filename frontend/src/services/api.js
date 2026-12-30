const API_BASE = import.meta.env.VITE_API_BASE || '';

const DEMO_ITEMS = [
  {
    id: 1,
    owner_id: 1,
    qr_token: 'FB-9A4C-2026',
    name: 'Student Laptop Backpack',
    category: 'bag',
    brand_or_model: 'Wildcraft Terra 30L',
    color: 'Matte Black',
    description: 'Backpack with gold keychain zipper pull',
    last_known_location: 'Engineering Block B',
    status: 'lost',
    qr_scan_count: 3,
    created_at: '2026-12-20T10:00:00Z',
    updated_at: '2026-12-20T10:00:00Z',
  },
  {
    id: 2,
    owner_id: 1,
    qr_token: 'FB-3K7M-2026',
    name: 'Car & Hostel Keyring',
    category: 'keys',
    brand_or_model: 'Honda Smart Key + Brass Tag',
    color: 'Silver & Gold',
    description: 'Set of 3 keys with engraved QR tag',
    last_known_location: 'Parking Lot C',
    status: 'protected',
    qr_scan_count: 0,
    created_at: '2026-12-21T09:00:00Z',
    updated_at: '2026-12-21T09:00:00Z',
  },
];

const DEMO_REPORTS = [
  {
    id: 1,
    item_id: 1,
    reporter_id: 1,
    report_type: 'lost',
    title: 'Lost Black Wildcraft Backpack near Engineering Block B',
    category: 'bag',
    location: 'Engineering Block B',
    zone: 'North Campus',
    incident_date: '2026-12-20',
    description: 'Left near 2nd floor seminar hall around 4 PM.',
    status: 'open',
    created_at: '2026-12-20T10:30:00Z',
  },
  {
    id: 2,
    item_id: 3,
    reporter_id: 2,
    report_type: 'found',
    title: 'Found Student ID Card with Orange Lanyard',
    category: 'id_card',
    location: 'Central Cafeteria',
    zone: 'Main Quad',
    incident_date: '2026-12-22',
    description: 'Found on table 4, handed to cafeteria desk.',
    status: 'matched',
    created_at: '2026-12-22T12:15:00Z',
  },
];

export function getAuthHeaders() {
  const token = localStorage.getItem('findback_token');
  return token ? { Authorization: `Bearer ${token}` } : {};
}

async function request(path, options = {}) {
  const res = await fetch(`${API_BASE}${path}`, {
    ...options,
    headers: {
      'Content-Type': 'application/json',
      ...getAuthHeaders(),
      ...(options.headers || {}),
    },
  });
  if (!res.ok) {
    const err = await res.json().catch(() => ({ detail: res.statusText }));
    throw new Error(err.detail || 'Request failed');
  }
  return res.json();
}

export const api = {
  register: (data) => request('/api/auth/register', { method: 'POST', body: JSON.stringify(data) }),
  login: (data) => request('/api/auth/login', { method: 'POST', body: JSON.stringify(data) }),
  me: () => request('/api/auth/me'),

  listItems: async () => {
    try {
      return await request('/api/items');
    } catch {
      return DEMO_ITEMS;
    }
  },
  createItem: (data) => request('/api/items', { method: 'POST', body: JSON.stringify(data) }),
  updateItem: (id, data) => request(`/api/items/${id}`, { method: 'PATCH', body: JSON.stringify(data) }),
  recoverItem: (id) => request(`/api/items/${id}/recover`, { method: 'POST' }),
  getTimeline: (id) => request(`/api/items/${id}/timeline`),

  scanQr: (token) => request(`/api/qr/${encodeURIComponent(token)}/scan`),

  listReports: async (params = {}) => {
    const qs = new URLSearchParams(
      Object.entries(params).filter(([, v]) => v !== undefined && v !== '')
    ).toString();
    try {
      return await request(`/api/reports${qs ? `?${qs}` : ''}`);
    } catch {
      return DEMO_REPORTS;
    }
  },
  createReport: (data) => request('/api/reports', { method: 'POST', body: JSON.stringify(data) }),

  getMessages: (qrToken) => request(`/api/messages/${encodeURIComponent(qrToken)}`),
  sendMessage: (data) => request('/api/messages', { method: 'POST', body: JSON.stringify(data) }),

  listClaims: () => request('/api/verification/claims'),
  submitClaim: (data) => request('/api/verification/claims', { method: 'POST', body: JSON.stringify(data) }),
  reviewClaim: (id, decision) =>
    request(`/api/verification/claims/${id}/review`, { method: 'POST', body: JSON.stringify(decision) }),

  getAnalytics: async () => {
    try {
      return await request('/api/analytics/summary');
    } catch {
      return {
        total_items: 14,
        lost_items: 4,
        found_items: 5,
        recovered_items: 5,
        recovery_rate_percent: 64.3,
        total_reports: 9,
        total_anonymous_messages: 22,
        total_qr_scans: 38,
        by_category: { bag: 5, keys: 4, id_card: 3, electronics: 2 },
        by_status: { protected: 4, lost: 4, found: 3, recovered: 3 },
        top_locations: [
          { location: 'Engineering Block B', count: 4 },
          { location: 'Central Cafeteria', count: 3 },
          { location: 'Central Library', count: 2 },
        ],
      };
    }
  },

  adminUsers: () => request('/api/admin/users'),
  adminItems: () => request('/api/admin/items'),
  adminToggleUser: (id) => request(`/api/admin/users/${id}/toggle`, { method: 'PATCH' }),
};
