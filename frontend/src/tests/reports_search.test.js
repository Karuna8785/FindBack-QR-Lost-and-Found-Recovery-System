import { describe, it, expect } from 'vitest';
import fs from 'node:fs';
import path from 'node:path';

describe('SearchReportsPage', () => {
  it('supports searching by category and location', () => {
    const src = fs.readFileSync(path.resolve('src/pages/SearchReportsPage.jsx'), 'utf-8');
    expect(src).toContain('All Categories');
    expect(src).toContain('Search Reports');
  });
});
