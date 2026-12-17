# EmptyEntity runtime API

- Module: EmptyEntity
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:26Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### EmptyEntity

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BigWorld", 
    "EmptyEntity", 
    "absolute_import"
  ]
}

### EmptyEntity.EmptyEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "onLeaveWorld"
  ], 
  "bases": [
    "BigWorld.Entity"
  ]
}

### EmptyEntity.EmptyEntity.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EmptyEntity.EmptyEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/EmptyEntity.py", 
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

- EmptyEntity.EmptyEntity — DECLARES_METHOD → EmptyEntity.EmptyEntity.onLeaveWorld (Runtime class dictionary)
- EmptyEntity.EmptyEntity — INHERITS → BigWorld.Entity (Runtime class __bases__)
- EmptyEntity — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:26Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 3 relationships.
