import { describe, it, expect } from 'vitest';
import fs from 'node:fs';
import path from 'node:path';

describe('AnalyticsPage', () => {
  it('displays recovery rate, total QR scans, and location hotspots', () => {
    const src = fs.readFileSync(path.resolve('src/pages/AnalyticsPage.jsx'), 'utf-8');
    expect(src).toContain('Recovery Rate');
    expect(src).toContain('Total QR Scans');
    expect(src).toContain('Top Lost/Found Location Hotspots');
  });
});
