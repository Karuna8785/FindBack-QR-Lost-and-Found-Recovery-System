import { describe, it, expect } from 'vitest';
import { api } from '../services/api';

describe('API Client Surface', () => {
  it('exposes auth, item, qr, report, message, verification, analytics, and admin methods', () => {
    expect(typeof api.register).toBe('function');
    expect(typeof api.login).toBe('function');
    expect(typeof api.listItems).toBe('function');
    expect(typeof api.scanQr).toBe('function');
    expect(typeof api.listReports).toBe('function');
    expect(typeof api.sendMessage).toBe('function');
    expect(typeof api.submitClaim).toBe('function');
    expect(typeof api.getAnalytics).toBe('function');
    expect(typeof api.adminUsers).toBe('function');
  });
});
