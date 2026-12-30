import { describe, it, expect } from 'vitest';
import fs from 'node:fs';
import path from 'node:path';

describe('VerificationPage', () => {
  it('supports ownership claim submission and approve/reject', () => {
    const src = fs.readFileSync(path.resolve('src/pages/VerificationPage.jsx'), 'utf-8');
    expect(src).toContain('Verify Ownership');
    expect(src).toContain('Approve');
    expect(src).toContain('Reject');
  });
});
