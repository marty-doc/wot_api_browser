# BotPoint runtime API

- Module: BotPoint
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:51:01Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### BotPoint

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BigWorld", 
    "BotPoint", 
    "LOG_DEBUG", 
    "absolute_import"
  ]
}

### BotPoint.BotPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "BigWorld.UserDataObject"
  ]
}

### BotPoint.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- BotPoint.BotPoint — INHERITS → BigWorld.UserDataObject (Runtime class __bases__)
- BotPoint — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:51:01Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 2 relationships.
