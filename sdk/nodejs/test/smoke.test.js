// EN: Smoke test - verifies the package metadata and the compiled build.
// VI: Smoke test - kiem tra metadata goi va ban build da bien dich.
const test = require('node:test');
const assert = require('node:assert');
const fs = require('node:fs');
const path = require('node:path');

test('package metadata is intact', () => {
  const pkg = require('../package.json');
  assert.strictEqual(typeof pkg.name, 'string');
  assert.ok(pkg.name.length > 0);
});

test('compiled output exists after build', () => {
  const dist = path.join(__dirname, '..', 'dist');
  assert.ok(fs.existsSync(dist), 'dist/ is missing - run npm run build first');
});

test('base URL is required (no default host)', () => {
  const { WafClient } = require('../dist');
  const saved = process.env.HITECHCLOUD_WAF_URL;
  delete process.env.HITECHCLOUD_WAF_URL;
  try {
    assert.throws(() => new WafClient(), /base URL is required/);
    assert.ok(new WafClient({ baseUrl: 'https://waf.example.com' }));
    process.env.HITECHCLOUD_WAF_URL = 'https://waf.example.com';
    assert.ok(new WafClient());
  } finally {
    if (saved === undefined) delete process.env.HITECHCLOUD_WAF_URL;
    else process.env.HITECHCLOUD_WAF_URL = saved;
  }
});
