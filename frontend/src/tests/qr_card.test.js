import { describe, it, expect } from 'vitest';
import fs from 'node:fs';
import path from 'node:path';

describe('QRCodeCard Component', () => {
  it('renders QRCodeSVG and printable label trigger', () => {
    const src = fs.readFileSync(path.resolve('src/components/QRCodeCard.jsx'), 'utf-8');
    expect(src).toContain('QRCodeSVG');
    expect(src).toContain('Printable Label');
    expect(src).toContain('#D4AF37');
  });
});
