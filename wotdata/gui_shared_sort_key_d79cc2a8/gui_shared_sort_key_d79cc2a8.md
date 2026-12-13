# gui.shared.sort_key runtime API

- Module: gui.shared.sort_key
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:31Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### gui.shared.sort_key

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "SortKey"
  ]
}

### gui.shared.sort_key.SortKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_cmp"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.sort_key.SortKey._cmp

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.sort_key.SortKey"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.sort_key.SortKey — DECLARES_METHOD → gui.shared.sort_key.SortKey._cmp (Runtime class dictionary)
- gui.shared.sort_key.SortKey — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:31Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 2 relationships.
