import { describe, it, expect } from 'vitest';
import fs from 'node:fs';
import path from 'node:path';

describe('PrintableQRLabel Component', () => {
  it('includes print trigger and privacy notice', () => {
    const src = fs.readFileSync(path.resolve('src/components/PrintableQRLabel.jsx'), 'utf-8');
    expect(src).toContain('window.print()');
    expect(src).toContain('OWNER PHONE HIDDEN');
  });
});
