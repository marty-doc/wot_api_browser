# gui.server_events.personal_progress runtime API

- Module: gui.server_events.personal_progress
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:44:22Z
- Symbols: 2
- Resources: 0

## Runtime symbols

### gui.server_events.personal_progress

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CONDITION_ICON", 
    "ORDERED_ICON_IDS", 
    "builders", 
    "collectors", 
    "formatters", 
    "metrics_wrappers", 
    "progress", 
    "storage", 
    "strategy", 
    "visitors"
  ]
}

### gui.server_events.personal_progress.CONDITION_ICON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "ASSIST", 
    "ASSIST_RADIO", 
    "ASSIST_STUN", 
    "ASSIST_STUN_DURATION", 
    "ASSIST_STUN_MULTY", 
    "ASSIST_TRACK", 
    "AWARD", 
    "BARREL_MARK", 
    "BASE_CAPTURE", 
    "BASE_DEF", 
    "BATTLES", 
    "CREDITS", 
    "DAMAGE", 
    "DAMAGE_BLOCK", 
    "DISCOVER", 
    "EXPERIENCE", 
    "FIRE", 
    "FOLDER", 
    "GET_DAMAGE", 
    "GET_HIT", 
    "HIT", 
    "HURT_1SHOT", 
    "HURT_VEHICLES", 
    "IMPROVE", 
    "KILL_1SHOT", 
    "KILL_VEHICLES", 
    "MAIN_REPEAT", 
    "MASTER", 
    "METERS", 
    "MODULE_CRIT", 
    "PREPARATION", 
    "PRESTIGE_POINTS", 
    "RAM", 
    "RANK_UP", 
    "SAVE_HP", 
    "SEC_ALIVE", 
    "SURVIVE", 
    "TIMES_GET_DAMAGE", 
    "TOP", 
    "WIN"
  ], 
  "bases": []
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.server_events.personal_progress — IMPORTS → gui.server_events.personal_progress.builders (Runtime module namespace reference)
- gui.server_events.personal_progress — IMPORTS → gui.server_events.personal_progress.collectors (Runtime module namespace reference)
- gui.server_events.personal_progress — IMPORTS → gui.server_events.personal_progress.formatters (Runtime module namespace reference)
- gui.server_events.personal_progress — IMPORTS → gui.server_events.personal_progress.metrics_wrappers (Runtime module namespace reference)
- gui.server_events.personal_progress — IMPORTS → gui.server_events.personal_progress.progress (Runtime module namespace reference)
- gui.server_events.personal_progress — IMPORTS → gui.server_events.personal_progress.storage (Runtime module namespace reference)
- gui.server_events.personal_progress — IMPORTS → gui.server_events.personal_progress.strategy (Runtime module namespace reference)
- gui.server_events.personal_progress — IMPORTS → gui.server_events.personal_progress.visitors (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:44:22Z | runtime_introspection | Read-only REPL inventory: 2 symbols and 8 relationships.
