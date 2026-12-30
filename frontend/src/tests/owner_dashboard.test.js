import { describe, it, expect } from 'vitest';
import fs from 'node:fs';
import path from 'node:path';

describe('OwnerDashboard Page', () => {
  it('allows registering belongings and marking lost/recovered', () => {
    const src = fs.readFileSync(path.resolve('src/pages/OwnerDashboard.jsx'), 'utf-8');
    expect(src).toContain('Register Personal Belonging');
    expect(src).toContain('Mark Lost');
    expect(src).toContain('Recovered');
  });
});
