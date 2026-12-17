# AimTrigger runtime API

- Module: AimTrigger
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:18Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### AimTrigger

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "AimTrigger", 
    "BigWorld", 
    "TriggersManager", 
    "absolute_import"
  ]
}

### AimTrigger.AimTrigger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "destroy"
  ], 
  "bases": [
    "BigWorld.UserDataObject"
  ]
}

### AimTrigger.AimTrigger.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AimTrigger.AimTrigger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AimTrigger.py", 
    "first_line": 24, 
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

- AimTrigger.AimTrigger — DECLARES_METHOD → AimTrigger.AimTrigger.destroy (Runtime class dictionary)
- AimTrigger.AimTrigger — INHERITS → BigWorld.UserDataObject (Runtime class __bases__)
- AimTrigger — IMPORTS → BigWorld (Runtime module namespace reference)
- AimTrigger — IMPORTS → TriggersManager (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:18Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 4 relationships.
