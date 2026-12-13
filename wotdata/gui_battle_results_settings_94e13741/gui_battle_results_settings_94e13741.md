# gui.battle_results.settings runtime API

- Module: gui.battle_results.settings
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:19:41Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### gui.battle_results.settings

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BATTLE_RESULTS_RECORD", 
    "CurrenciesConstants", 
    "EMBLEM_TYPE", 
    "FACTOR_VALUE", 
    "PLAYER_TEAM_RESULT", 
    "PREMIUM_STATE", 
    "PROGRESS_ACTION", 
    "UI_VISIBILITY"
  ]
}

### gui.battle_results.settings.BATTLE_RESULTS_RECORD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ARENA_UNIQUE_ID", 
    "AVATARS", 
    "COMMON", 
    "COMMON_BOTS", 
    "PERSONAL", 
    "PERSONAL_AVATAR", 
    "PLAYERS", 
    "TOP_LEVEL_RECORDS", 
    "VEHICLES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.settings.CurrenciesConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "COMMON_CURRENCY", 
    "CREDITS", 
    "CRYSTAL", 
    "FREE_XP", 
    "GOLD", 
    "MULTY_FREE_XP", 
    "MULTY_XP", 
    "TMEN_XP", 
    "XP_COST"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.settings.EMBLEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "CLAN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.settings.FACTOR_VALUE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ADDITIONAL_BONUS_ONE_FACTOR", 
    "ADDITIONAL_BONUS_ZERO_FACTOR", 
    "BASE_CREDITS_FACTOR", 
    "BASE_TMEN_XP_FACTOR", 
    "BASE_XP_FACTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.settings.PLAYER_TEAM_RESULT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "DEFEAT", 
    "DRAW", 
    "ENDED", 
    "WIN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.settings.PREMIUM_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BOUGHT", 
    "BUY_ENABLED", 
    "HAS_ALREADY", 
    "NONE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.settings.PROGRESS_ACTION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "NEW_FREE_SKILL_UNLOCK_TYPE", 
    "NEW_SKILL_UNLOCK_TYPE", 
    "PURCHASE_UNLOCK_TYPE", 
    "RESEARCH_UNLOCK_TYPE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.settings.UI_VISIBILITY

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "SHOW_RESOURCES", 
    "SHOW_SQUAD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_results.settings.BATTLE_RESULTS_RECORD — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.settings.CurrenciesConstants — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.settings.EMBLEM_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.settings.FACTOR_VALUE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.settings.PLAYER_TEAM_RESULT — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.settings.PREMIUM_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.settings.PROGRESS_ACTION — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.settings.UI_VISIBILITY — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:44:26Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 8 relationships.
