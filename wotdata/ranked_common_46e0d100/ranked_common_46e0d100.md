# ranked_common runtime API

- Module: ranked_common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:41Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### ranked_common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "SwitchState", 
    "absolute_import", 
    "getShieldsConfig", 
    "season_common"
  ]
}

### ranked_common.SwitchState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "DISABLED", 
    "ENABLED", 
    "HIDDEN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ranked_common.getShieldsConfig

- Kind: function
- Signature: (rankedConfig, now)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "rankedConfig", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ranked_common.py", 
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

- ranked_common.SwitchState — INHERITS → __builtin__.object (Runtime class __bases__)
- ranked_common — IMPORTS → season_common (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:41Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 2 relationships.
