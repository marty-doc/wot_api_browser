# last_stand.gui.server_events.bonuses runtime API

- Module: last_stand.gui.server_events.bonuses
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:38Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### last_stand.gui.server_events.bonuses

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BoosterTokenBonus", 
    "BoostersSettings", 
    "ProgressPointTokenBonus", 
    "ProgressPointsSettings", 
    "TokensBonus", 
    "absolute_import", 
    "boosterTokenChecker", 
    "progressPointTokenChecker"
  ]
}

### last_stand.gui.server_events.bonuses.BoosterTokenBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.TokensBonus"
  ]
}

### last_stand.gui.server_events.bonuses.BoosterTokenBonus.isShowInGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.server_events.bonuses.BoosterTokenBonus"
}

### last_stand.gui.server_events.bonuses.BoostersSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BONUS_NAME", 
    "TOKEN_PREFIX", 
    "TOKEN_TTL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.server_events.bonuses.ProgressPointTokenBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.TokensBonus"
  ]
}

### last_stand.gui.server_events.bonuses.ProgressPointTokenBonus.isShowInGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.server_events.bonuses.ProgressPointTokenBonus"
}

### last_stand.gui.server_events.bonuses.ProgressPointsSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BONUS_NAME", 
    "NOTIFY_TOKEN", 
    "TOKEN", 
    "TOKEN_LIMIT", 
    "TOKEN_TTL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.server_events.bonuses.TokensBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "TOKENS", 
    "_TOKEN_RECORD", 
    "formatValue", 
    "getCount", 
    "getTokens", 
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

### last_stand.gui.server_events.bonuses.TokensBonus.formatValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.server_events.bonuses.TokensBonus"
}

### last_stand.gui.server_events.bonuses.TokensBonus.getCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.server_events.bonuses.TokensBonus"
}

### last_stand.gui.server_events.bonuses.TokensBonus.getTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.server_events.bonuses.TokensBonus"
}

### last_stand.gui.server_events.bonuses.TokensBonus.isShowInGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.server_events.bonuses.TokensBonus"
}

### last_stand.gui.server_events.bonuses.boosterTokenChecker

- Kind: function
- Signature: (tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.server_events.bonuses.progressPointTokenChecker

- Kind: function
- Signature: (tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.gui.server_events.bonuses.BoosterTokenBonus — DECLARES_METHOD → last_stand.gui.server_events.bonuses.BoosterTokenBonus.isShowInGUI (Runtime class dictionary)
- last_stand.gui.server_events.bonuses.BoosterTokenBonus — INHERITS → gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- last_stand.gui.server_events.bonuses.BoostersSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.server_events.bonuses.ProgressPointTokenBonus — DECLARES_METHOD → last_stand.gui.server_events.bonuses.ProgressPointTokenBonus.isShowInGUI (Runtime class dictionary)
- last_stand.gui.server_events.bonuses.ProgressPointTokenBonus — INHERITS → gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- last_stand.gui.server_events.bonuses.ProgressPointsSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.server_events.bonuses.TokensBonus — DECLARES_METHOD → last_stand.gui.server_events.bonuses.TokensBonus.formatValue (Runtime class dictionary)
- last_stand.gui.server_events.bonuses.TokensBonus — DECLARES_METHOD → last_stand.gui.server_events.bonuses.TokensBonus.getCount (Runtime class dictionary)
- last_stand.gui.server_events.bonuses.TokensBonus — DECLARES_METHOD → last_stand.gui.server_events.bonuses.TokensBonus.getTokens (Runtime class dictionary)
- last_stand.gui.server_events.bonuses.TokensBonus — DECLARES_METHOD → last_stand.gui.server_events.bonuses.TokensBonus.isShowInGUI (Runtime class dictionary)
- last_stand.gui.server_events.bonuses.TokensBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:38Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 11 relationships.
