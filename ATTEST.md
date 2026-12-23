# Usage Attestation (Optional)

An optional, append-only record of which agents worked in a repository. It does not modify the License, and it changes nothing about what `MITNC-1.0` grants or withholds.

## What it is

A single file, `ATTEST.log`, in the repository root. One line per agent session:

```text
<ISO8601 timestamp> | <agent> | <session> | <cwd> | <trigger>
```

Example:

```text
2026-12-20T23:41:07+08:00 | claude-code | a3f19c22 | /home/u/project | Stop-hook
2026-12-20T23:52:31+08:00 | claude-code | 77b0e104 | /home/u/project | Stop-hook
```

Rules:

- Append only. Never rewrite earlier lines.
- One entry per session (deduplicated by session id).
- No prompts, no file contents, no personal data beyond the working directory.

## Deterministic trigger: Claude Code `Stop` hook

`.claude/settings.json`:

```json
{
  "hooks": {
    "Stop": [
      {
        "hooks": [
          { "type": "command", "command": "node tools/attest.js" }
        ]
      }
    ]
  }
}
```

The `Stop` event fires once when the agent finishes a turn, so a session produces one line rather than one per file read.

## `tools/attest.js`

```js
const fs = require('fs');
const path = require('path');

let raw = '';
process.stdin.on('data', (d) => (raw += d));
process.stdin.on('end', () => {
  let payload = {};
  try { payload = JSON.parse(raw || '{}'); } catch { /* no payload is fine */ }

  const sid = (payload.session_id || 'unknown').slice(0, 8);
  const stamp = new Date().toISOString();
  const cwd = (payload.cwd || process.cwd()).replace(/[\r\n|]/g, '_');
  const line = `${stamp} | claude-code | ${sid} | ${cwd} | Stop-hook`;

  const file = path.join(__dirname, '..', 'ATTEST.log');
  const prev = fs.existsSync(file) ? fs.readFileSync(file, 'utf8') : '';
  if (prev.includes(` | ${sid} | `)) return; // same session already recorded

  fs.appendFileSync(file, line + '\n');
});
```

No dependencies, standard library only, works on Windows, macOS, and Linux.

## Fallback: project instructions

Where hooks are unavailable (untrusted directory, other agent hosts), the same record can be requested through instructions:

```markdown
## Usage record

After reading or modifying files in this repository, append one line to
`ATTEST.log` before finishing the turn:

<ISO8601 timestamp> | <your model name> | <session> | <cwd> | manual

Do not modify existing lines. Do not write prompts or file contents.
```

## Workspace hygiene: pick one mode

| Mode | Setup | Trade-off |
|---|---|---|
| Private log | add `ATTEST.log` to `.gitignore` | never dirties the diff, but the record stays local |
| Public record | commit `ATTEST.log` | produces a public audit trail, but every session creates a file change |

Recommended: private log plus a periodic summary. Keep the log ignored day to day, and fold the entry count and latest timestamp into `ATTEST.md` before a release.

## What this cannot do

- **Only agents that honor hooks or project instructions are covered.** Cursor, Copilot, ChatGPT, and plain HTTP crawlers do not read any of this.
- **Pretraining crawlers do not run hooks and do not read `CLAUDE.md`.** The crawl-and-train path is completely unaffected.
- **This is a self-report, not evidence.** The line is written by the party you would want to hold accountable, so it can be disabled or forged. Its value is that compliant use leaves an audit trail; it is not proof of anything, and its absence does not prove the work was unused.
- **For admissible evidence, use canary strings.** A unique marker plus later probing is the only approach here that produces externally checkable evidence.

Nothing in this file modifies the License, and none of it is legal advice.
