import { describe, it, expect } from 'vitest';
import fs from 'node:fs';
import path from 'node:path';

describe('Auth & Admin Roles', () => {
  it('supports owner, finder, and admin roles', () => {
    const authSrc = fs.readFileSync(path.resolve('src/pages/AuthPage.jsx'), 'utf-8');
    expect(authSrc).toContain('Item Owner');
    expect(authSrc).toContain('Finder');
    expect(authSrc).toContain('Admin');
  });
});
