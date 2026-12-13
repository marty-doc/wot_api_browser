# ConeVisibility runtime API

- Module: ConeVisibility
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:39:55Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### ConeVisibility

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BigWorld", 
    "ConeVisibility", 
    "absolute_import"
  ]
}

### ConeVisibility.ConeVisibility

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "onEnterWorld", 
    "onLeaveWorld"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### ConeVisibility.ConeVisibility.onEnterWorld

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ConeVisibility.ConeVisibility"
}

### ConeVisibility.ConeVisibility.onLeaveWorld

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ConeVisibility.ConeVisibility"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- ConeVisibility.ConeVisibility — DECLARES_METHOD → ConeVisibility.ConeVisibility.onEnterWorld (Runtime class dictionary)
- ConeVisibility.ConeVisibility — DECLARES_METHOD → ConeVisibility.ConeVisibility.onLeaveWorld (Runtime class dictionary)
- ConeVisibility.ConeVisibility — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- ConeVisibility — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:55Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 4 relationships.
