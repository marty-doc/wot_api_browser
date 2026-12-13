# WeakMixin runtime API

- Module: WeakMixin
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:38:08Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### WeakMixin

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "Tapped", 
    "WeakMixin", 
    "absolute_import", 
    "getmodule", 
    "viewitems", 
    "weakref"
  ]
}

### WeakMixin.Tapped

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "tap"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### WeakMixin.Tapped.tap

- Kind: method
- Signature: (self, *appliers, **props)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WeakMixin.Tapped"
}

### WeakMixin.WeakMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### WeakMixin.getmodule

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### WeakMixin.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- WeakMixin.Tapped — DECLARES_METHOD → WeakMixin.Tapped.tap (Runtime class dictionary)
- WeakMixin.Tapped — INHERITS → __builtin__.object (Runtime class __bases__)
- WeakMixin.WeakMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- WeakMixin — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:38:08Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 4 relationships.
