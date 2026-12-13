# AimTrigger runtime API

- Module: AimTrigger
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:27Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### AimTrigger

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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
  "attribute_count": 5, 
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
  "owner_class": "AimTrigger.AimTrigger"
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

- 2026-12-12T22:37:27Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 4 relationships.
