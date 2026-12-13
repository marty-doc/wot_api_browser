# future.types.newobject runtime API

- Module: future.types.newobject
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:21Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### future.types.newobject

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "newobject"
  ]
}

### future.types.newobject.newobject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.types.newobject.newobject.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newobject.newobject"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- future.types.newobject.newobject — DECLARES_METHOD → future.types.newobject.newobject.next (Runtime class dictionary)
- future.types.newobject.newobject — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:43Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 2 relationships.
