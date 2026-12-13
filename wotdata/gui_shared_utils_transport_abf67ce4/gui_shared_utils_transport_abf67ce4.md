# gui.shared.utils.transport runtime API

- Module: gui.shared.utils.transport
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:49Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### gui.shared.utils.transport

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "LOG_ERROR", 
    "absolute_import", 
    "pickle", 
    "z_dumps", 
    "z_loads", 
    "zlib"
  ]
}

### gui.shared.utils.transport.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.transport.z_dumps

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.transport.z_loads

- Kind: function
- Signature: (value)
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

- gui.shared.utils.transport — IMPORTS → future.moves.pickle (Runtime module namespace reference)
- gui.shared.utils.transport — IMPORTS → zlib (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:49Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 2 relationships.
