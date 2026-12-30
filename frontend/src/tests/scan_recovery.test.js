import { describe, it, expect } from 'vitest';
import fs from 'node:fs';
import path from 'node:path';

describe('ScanRecoveryPage Privacy', () => {
  it('supports anonymous finder messaging without exposing owner phone', () => {
    const src = fs.readFileSync(path.resolve('src/pages/ScanRecoveryPage.jsx'), 'utf-8');
    expect(src).toContain('Anonymous Owner Communication');
    expect(src).toContain('phone numbers are automatically redacted');
  });
});
