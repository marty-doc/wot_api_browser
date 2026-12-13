# frontline_common.constants runtime API

- Module: frontline_common.constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:47Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### frontline_common.constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ACCOUNT_DEFAULT_SETTINGS", 
    "AccountSettingsKeys", 
    "CallbackDataNames", 
    "absolute_import"
  ]
}

### frontline_common.constants.AccountSettingsKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "EVENT_KEY", 
    "RENT_BANNER_CLICKED", 
    "REWARD_TOKENS_RECEIVED", 
    "SKILL_POINTS_SHOWN", 
    "WELCOME_SCREEN_VIEWED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline_common.constants.CallbackDataNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "FL_MODIFIER"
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

- frontline_common.constants.AccountSettingsKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline_common.constants.CallbackDataNames — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:01Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 2 relationships.
