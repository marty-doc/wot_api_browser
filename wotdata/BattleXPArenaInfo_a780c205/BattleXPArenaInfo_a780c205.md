# BattleXPArenaInfo runtime API

- Module: BattleXPArenaInfo
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:50:49Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### BattleXPArenaInfo

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BattleXPArenaInfo", 
    "BigWorld", 
    "absolute_import"
  ]
}

### BattleXPArenaInfo.BattleXPArenaInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_BattleXPArenaInfo__setAverageLevel", 
    "set_vehiclesAverageBattleLevel"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### BattleXPArenaInfo.BattleXPArenaInfo._BattleXPArenaInfo__setAverageLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleXPArenaInfo.BattleXPArenaInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/BattleXPArenaInfo.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleXPArenaInfo.BattleXPArenaInfo.set_vehiclesAverageBattleLevel

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleXPArenaInfo.BattleXPArenaInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/BattleXPArenaInfo.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- BattleXPArenaInfo.BattleXPArenaInfo — DECLARES_METHOD → BattleXPArenaInfo.BattleXPArenaInfo._BattleXPArenaInfo__setAverageLevel (Runtime class dictionary)
- BattleXPArenaInfo.BattleXPArenaInfo — DECLARES_METHOD → BattleXPArenaInfo.BattleXPArenaInfo.set_vehiclesAverageBattleLevel (Runtime class dictionary)
- BattleXPArenaInfo.BattleXPArenaInfo — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- BattleXPArenaInfo — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:50:49Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 4 relationships.
