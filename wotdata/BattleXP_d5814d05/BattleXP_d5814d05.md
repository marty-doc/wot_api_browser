# BattleXP runtime API

- Module: BattleXP
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:50:49Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### BattleXP

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BattleXP", 
    "BigWorld", 
    "absolute_import"
  ]
}

### BattleXP.BattleXP

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "onEnterWorld", 
    "onLeaveWorld", 
    "set_battleXP", 
    "set_battleXpLvlData"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### BattleXP.BattleXP.onEnterWorld

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleXP.BattleXP", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/BattleXP.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### BattleXP.BattleXP.onLeaveWorld

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleXP.BattleXP", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/BattleXP.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### BattleXP.BattleXP.set_battleXP

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleXP.BattleXP", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "battle_royale/scripts/client/BattleXP.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleXP.BattleXP.set_battleXpLvlData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleXP.BattleXP", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "battle_royale/scripts/client/BattleXP.py", 
    "first_line": 21, 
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

- BattleXP.BattleXP — DECLARES_METHOD → BattleXP.BattleXP.onEnterWorld (Runtime class dictionary)
- BattleXP.BattleXP — DECLARES_METHOD → BattleXP.BattleXP.onLeaveWorld (Runtime class dictionary)
- BattleXP.BattleXP — DECLARES_METHOD → BattleXP.BattleXP.set_battleXP (Runtime class dictionary)
- BattleXP.BattleXP — DECLARES_METHOD → BattleXP.BattleXP.set_battleXpLvlData (Runtime class dictionary)
- BattleXP.BattleXP — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- BattleXP — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:50:49Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 6 relationships.
