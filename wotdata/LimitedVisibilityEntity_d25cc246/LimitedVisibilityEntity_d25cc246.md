# LimitedVisibilityEntity runtime API

- Module: LimitedVisibilityEntity
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:47Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### LimitedVisibilityEntity

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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
  "attribute_count": 5, 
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
  "owner_class": "LimitedVisibilityEntity.EmptyEntity"
}

### LimitedVisibilityEntity.LimitedVisibilityEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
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

- 2026-12-13T12:33:47Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 3 relationships.
