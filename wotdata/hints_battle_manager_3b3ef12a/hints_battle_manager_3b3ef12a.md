# hints.battle.manager runtime API

- Module: hints.battle.manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:51:10Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### hints.battle.manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "SCHEMA_TAG", 
    "absolute_import", 
    "clientHintSchema", 
    "get", 
    "init", 
    "manager", 
    "typing"
  ]
}

### hints.battle.manager.SCHEMA_TAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### hints.battle.manager.get

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/hints/battle/manager.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints.battle.manager.init

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/hints/battle/manager.py", 
    "first_line": 15, 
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

- hints.battle.manager — IMPORTS → hints_common.battle.manager (Runtime module namespace reference)
- hints.battle.manager — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:51:10Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 2 relationships.
