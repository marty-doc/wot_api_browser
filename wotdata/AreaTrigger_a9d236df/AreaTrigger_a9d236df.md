# AreaTrigger runtime API

- Module: AreaTrigger
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:14:07Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### AreaTrigger

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "AreaTrigger", 
    "BigWorld", 
    "TriggersManager", 
    "absolute_import"
  ]
}

### AreaTrigger.AreaTrigger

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

### AreaTrigger.AreaTrigger.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaTrigger.AreaTrigger"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- AreaTrigger.AreaTrigger — DECLARES_METHOD → AreaTrigger.AreaTrigger.destroy (Runtime class dictionary)
- AreaTrigger.AreaTrigger — INHERITS → BigWorld.UserDataObject (Runtime class __bases__)
- AreaTrigger — IMPORTS → BigWorld (Runtime module namespace reference)
- AreaTrigger — IMPORTS → TriggersManager (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:28Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 4 relationships.
