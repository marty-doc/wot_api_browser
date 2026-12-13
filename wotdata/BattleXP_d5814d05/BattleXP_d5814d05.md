# BattleXP runtime API

- Module: BattleXP
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:15:05Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### BattleXP

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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
  "attribute_count": 8, 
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
  "owner_class": "BattleXP.BattleXP"
}

### BattleXP.BattleXP.onLeaveWorld

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleXP.BattleXP"
}

### BattleXP.BattleXP.set_battleXP

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleXP.BattleXP"
}

### BattleXP.BattleXP.set_battleXpLvlData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleXP.BattleXP"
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

- 2026-12-12T22:38:17Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 6 relationships.
