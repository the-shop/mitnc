// Optional usage attestation. Appends one line to ATTEST.log per agent session.
// Standard library only. See ATTEST.md.
const fs = require('fs');
const path = require('path');

let raw = '';
process.stdin.on('data', (d) => (raw += d));
process.stdin.on('end', () => {
  let payload = {};
  try {
    payload = JSON.parse(raw || '{}');
  } catch {
    // no payload is fine
  }

  const sid = (payload.session_id || 'unknown').slice(0, 8);
  const stamp = new Date().toISOString();
  const cwd = (payload.cwd || process.cwd()).replace(/[\r\n|]/g, '_');
  const line = stamp + ' | claude-code | ' + sid + ' | ' + cwd + ' | Stop-hook';

  const file = path.join(__dirname, '..', 'ATTEST.log');
  const prev = fs.existsSync(file) ? fs.readFileSync(file, 'utf8') : '';
  if (prev.indexOf(' | ' + sid + ' | ') !== -1) return; // same session already recorded

  fs.appendFileSync(file, line + '\n');
});
