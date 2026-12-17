# WoT Client Knowledge

Updated: 2026-12-17T13:16:01Z

## Rules

- Read-only static source analysis and REPL observations; never close or restart the client.
- Store concise findings, not copies of scripts, XML or binary assets.
- Knowledge uses JSON and Markdown records; large collections may use JSONL shards.
- Every individual knowledge file is limited to 99 MiB (103,809,024 bytes).
- Full Scan starts a fresh live REPL traversal from the runtime root on every run; legacy traversal checkpoints are ignored.
- Existing knowledge records are retained as historical evidence; the active scan queue and phase statuses are never resumed.

## Modules

| Module | Status | Symbols | Resources | Pending tasks |
|---|---|---:|---:|---:|
| [ResearchErrors](ResearchErrors_85e2c48b/ResearchErrors_85e2c48b.md) | needs_review | 0 | 0 | 0 |
