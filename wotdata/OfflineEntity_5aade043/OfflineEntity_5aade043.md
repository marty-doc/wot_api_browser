# OfflineEntity runtime API

- Module: OfflineEntity
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:48Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### OfflineEntity

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BigWorld", 
    "OfflineEntity", 
    "absolute_import"
  ]
}

### OfflineEntity.OfflineEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "handleKeyEvent", 
    "inputHandler", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "prerequisites"
  ], 
  "bases": [
    "BigWorld.Entity"
  ]
}

### OfflineEntity.OfflineEntity.handleKeyEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OfflineEntity.OfflineEntity"
}

### OfflineEntity.OfflineEntity.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OfflineEntity.OfflineEntity"
}

### OfflineEntity.OfflineEntity.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OfflineEntity.OfflineEntity"
}

### OfflineEntity.OfflineEntity.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OfflineEntity.OfflineEntity"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- OfflineEntity.OfflineEntity — DECLARES_METHOD → OfflineEntity.OfflineEntity.handleKeyEvent (Runtime class dictionary)
- OfflineEntity.OfflineEntity — DECLARES_METHOD → OfflineEntity.OfflineEntity.onEnterWorld (Runtime class dictionary)
- OfflineEntity.OfflineEntity — DECLARES_METHOD → OfflineEntity.OfflineEntity.onLeaveWorld (Runtime class dictionary)
- OfflineEntity.OfflineEntity — DECLARES_METHOD → OfflineEntity.OfflineEntity.prerequisites (Runtime class dictionary)
- OfflineEntity.OfflineEntity — INHERITS → BigWorld.Entity (Runtime class __bases__)
- OfflineEntity — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:48Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 6 relationships.
