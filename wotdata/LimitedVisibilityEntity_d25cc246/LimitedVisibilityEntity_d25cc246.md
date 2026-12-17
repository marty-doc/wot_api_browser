# LimitedVisibilityEntity runtime API

- Module: LimitedVisibilityEntity
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:03:29Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### LimitedVisibilityEntity

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "EmptyEntity", 
    "LimitedVisibilityEntity", 
    "absolute_import"
  ]
}

### LimitedVisibilityEntity.EmptyEntity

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

### LimitedVisibilityEntity.EmptyEntity.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LimitedVisibilityEntity.EmptyEntity", 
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

### LimitedVisibilityEntity.LimitedVisibilityEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "EmptyEntity.EmptyEntity"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- LimitedVisibilityEntity.EmptyEntity — DECLARES_METHOD → LimitedVisibilityEntity.EmptyEntity.onLeaveWorld (Runtime class dictionary)
- LimitedVisibilityEntity.EmptyEntity — INHERITS → BigWorld.Entity (Runtime class __bases__)
- LimitedVisibilityEntity.LimitedVisibilityEntity — INHERITS → EmptyEntity.EmptyEntity (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:03:29Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 3 relationships.
