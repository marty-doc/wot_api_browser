# InBattleUpgradeReadiness runtime API

- Module: InBattleUpgradeReadiness
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:57:32Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### InBattleUpgradeReadiness

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BigWorld", 
    "InBattleUpgradeReadiness", 
    "absolute_import"
  ]
}

### InBattleUpgradeReadiness.InBattleUpgradeReadiness

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "onEnterWorld", 
    "onLeaveWorld"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### InBattleUpgradeReadiness.InBattleUpgradeReadiness.onEnterWorld

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "InBattleUpgradeReadiness.InBattleUpgradeReadiness", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/InBattleUpgradeReadiness.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### InBattleUpgradeReadiness.InBattleUpgradeReadiness.onLeaveWorld

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "InBattleUpgradeReadiness.InBattleUpgradeReadiness", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/InBattleUpgradeReadiness.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- InBattleUpgradeReadiness.InBattleUpgradeReadiness — DECLARES_METHOD → InBattleUpgradeReadiness.InBattleUpgradeReadiness.onEnterWorld (Runtime class dictionary)
- InBattleUpgradeReadiness.InBattleUpgradeReadiness — DECLARES_METHOD → InBattleUpgradeReadiness.InBattleUpgradeReadiness.onLeaveWorld (Runtime class dictionary)
- InBattleUpgradeReadiness.InBattleUpgradeReadiness — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- InBattleUpgradeReadiness — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:57:32Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 4 relationships.
