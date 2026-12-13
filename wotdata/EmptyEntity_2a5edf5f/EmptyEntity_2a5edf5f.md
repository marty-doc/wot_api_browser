# EmptyEntity runtime API

- Module: EmptyEntity
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:07Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### EmptyEntity

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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
  "attribute_count": 5, 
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
  "owner_class": "EmptyEntity.EmptyEntity"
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

- 2026-12-12T22:40:19Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 3 relationships.
