# ProtectionZone runtime API

- Module: ProtectionZone
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:26Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### ProtectionZone

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BigWorld", 
    "LOG_DEBUG", 
    "Math", 
    "ProtectionZone", 
    "absolute_import"
  ]
}

### ProtectionZone.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ProtectionZone.ProtectionZone

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "bound", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "set_isActive"
  ], 
  "bases": [
    "BigWorld.Entity"
  ]
}

### ProtectionZone.ProtectionZone.bound

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ProtectionZone.ProtectionZone"
}

### ProtectionZone.ProtectionZone.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ProtectionZone.ProtectionZone"
}

### ProtectionZone.ProtectionZone.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ProtectionZone.ProtectionZone"
}

### ProtectionZone.ProtectionZone.set_isActive

- Kind: method
- Signature: (self, oldValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ProtectionZone.ProtectionZone"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- ProtectionZone.ProtectionZone — DECLARES_METHOD → ProtectionZone.ProtectionZone.onEnterWorld (Runtime class dictionary)
- ProtectionZone.ProtectionZone — DECLARES_METHOD → ProtectionZone.ProtectionZone.onLeaveWorld (Runtime class dictionary)
- ProtectionZone.ProtectionZone — DECLARES_METHOD → ProtectionZone.ProtectionZone.set_isActive (Runtime class dictionary)
- ProtectionZone.ProtectionZone — DECLARES_PROPERTY → ProtectionZone.ProtectionZone.bound (Runtime property descriptor)
- ProtectionZone.ProtectionZone — INHERITS → BigWorld.Entity (Runtime class __bases__)
- ProtectionZone — IMPORTS → BigWorld (Runtime module namespace reference)
- ProtectionZone — IMPORTS → Math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:26Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 7 relationships.
