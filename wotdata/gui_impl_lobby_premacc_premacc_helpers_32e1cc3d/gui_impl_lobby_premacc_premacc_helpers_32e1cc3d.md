# gui.impl.lobby.premacc.premacc_helpers runtime API

- Module: gui.impl.lobby.premacc.premacc_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:23:07Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### gui.impl.lobby.premacc.premacc_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BattleResultsBonusConstants", 
    "_logger", 
    "logging", 
    "validateAdditionalBonusMultiplier"
  ]
}

### gui.impl.lobby.premacc.premacc_helpers.BattleResultsBonusConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "LOST_BATTLE_BACKGROUND_MULTIPLIER", 
    "MAX_MULTIPLIER", 
    "MIN_MULTIPLIER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.premacc.premacc_helpers._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.impl.lobby.premacc.premacc_helpers.validateAdditionalBonusMultiplier

- Kind: function
- Signature: (multiplier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "multiplier"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/premacc/premacc_helpers.py", 
    "first_line": 12, 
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

- gui.impl.lobby.premacc.premacc_helpers.BattleResultsBonusConstants — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.premacc.premacc_helpers — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.premacc.premacc_helpers — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:23:07Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 3 relationships.
