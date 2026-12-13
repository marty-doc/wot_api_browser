# gui.battle_control.controllers.spam_protection.spam_constants runtime API

- Module: gui.battle_control.controllers.spam_protection.spam_constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:43:13Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.spam_protection.spam_constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "DEFAULT_COOLDOWN", 
    "IntEnum", 
    "SPAM_COOLDOWNS", 
    "SpamEvents", 
    "absolute_import"
  ]
}

### gui.battle_control.controllers.spam_protection.spam_constants.DEFAULT_COOLDOWN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.battle_control.controllers.spam_protection.spam_constants.IntEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.int", 
    "enum.Enum"
  ]
}

### gui.battle_control.controllers.spam_protection.spam_constants.SpamEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "ALLY_HIT_MESSAGE", 
    "AUTO_SHOOT_TRACER_SOUND", 
    "FULLSCREEN_EFFECT", 
    "MARKERS_HIT_STATE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_control.controllers.spam_protection.spam_constants.IntEnum — INHERITS → __builtin__.int (Runtime class __bases__)
- gui.battle_control.controllers.spam_protection.spam_constants.IntEnum — INHERITS → enum.Enum (Runtime class __bases__)
- gui.battle_control.controllers.spam_protection.spam_constants.SpamEvents — INHERITS → enum.IntEnum (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:43:13Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 3 relationships.
