# crystal_rewards_common runtime API

- Module: crystal_rewards_common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:53Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### crystal_rewards_common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ARENA_BONUS_TYPE_NAMES", 
    "SoftException", 
    "absolute_import", 
    "readCrystalRewards"
  ]
}

### crystal_rewards_common.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### crystal_rewards_common.readCrystalRewards

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "section", 
      "logId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/crystal_rewards_common.py", 
    "first_line": 7, 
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

- crystal_rewards_common.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:53Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 1 relationships.
