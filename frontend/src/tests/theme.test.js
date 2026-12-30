import { describe, it, expect } from 'vitest';
import fs from 'node:fs';
import path from 'node:path';

describe('FindBack Color Theme Tokens', () => {
  it('defines gold, black, orange, green, and silver CSS variables', () => {
    const css = fs.readFileSync(path.resolve('src/styles/tokens.css'), 'utf-8');
    expect(css).toContain('--fb-black: #0a0a0c');
    expect(css).toContain('--fb-gold: #d4af37');
    expect(css).toContain('--fb-orange: #ff6b1a');
    expect(css).toContain('--fb-green: #10b981');
    expect(css).toContain('--fb-silver: #c0c5ce');
  });
});
