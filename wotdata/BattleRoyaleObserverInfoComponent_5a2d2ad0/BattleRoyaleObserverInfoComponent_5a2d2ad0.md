# BattleRoyaleObserverInfoComponent runtime API

- Module: BattleRoyaleObserverInfoComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:50:48Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### BattleRoyaleObserverInfoComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BattleRoyaleObserverInfoComponent", 
    "BigWorld", 
    "Event", 
    "absolute_import"
  ]
}

### BattleRoyaleObserverInfoComponent.BattleRoyaleObserverInfoComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "onTeamsMayRespawnChanged", 
    "set_teamsMayRespawn"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### BattleRoyaleObserverInfoComponent.BattleRoyaleObserverInfoComponent.set_teamsMayRespawn

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleRoyaleObserverInfoComponent.BattleRoyaleObserverInfoComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/BattleRoyaleObserverInfoComponent.py", 
    "first_line": 11, 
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

- BattleRoyaleObserverInfoComponent.BattleRoyaleObserverInfoComponent — DECLARES_METHOD → BattleRoyaleObserverInfoComponent.BattleRoyaleObserverInfoComponent.set_teamsMayRespawn (Runtime class dictionary)
- BattleRoyaleObserverInfoComponent.BattleRoyaleObserverInfoComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- BattleRoyaleObserverInfoComponent — IMPORTS → BigWorld (Runtime module namespace reference)
- BattleRoyaleObserverInfoComponent — IMPORTS → Event (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:50:48Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 4 relationships.
