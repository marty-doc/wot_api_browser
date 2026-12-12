# WoT Client Knowledge

Persistent, evidence-based knowledge from static project source analysis and the running client.

## Rules

- First analyze project `wot_api_browser/res/` recursively; then deepen and verify findings through the already-running client using read-only REPL calls.
- Never close, restart, or change the game state.
- Store concise findings, not copies of scripts, XML or binary assets.
- Knowledge records use JSON and Markdown; large collections may be split into JSONL shards.
- Every individual knowledge file is limited to 99 MiB (103,809,024 bytes).
- Full Scan re-analyzes all Python files under project `res/`, then performs read-only REPL research; Scan resumes saved checkpoints.
- Preserve existing findings, unknowns and pending tasks. Full Scan never erases.

## Resource file types

- `FileTypes/catalog.md` — observed extensions and occurrence counts from the client `res` scan.
- `FileTypes/README.md` — researched short descriptions, intended roles, confidence levels, and references for all 56 observed file-type buckets.
- Ambiguous extensions remain explicitly unconfirmed until sample-file inspection establishes their format.
