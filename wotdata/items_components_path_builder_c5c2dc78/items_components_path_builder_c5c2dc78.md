# items.components.path_builder runtime API

- Module: items.components.path_builder
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:43Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### items.components.path_builder

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_SEPARATOR", 
    "_chains", 
    "absolute_import", 
    "init", 
    "makeIndexes", 
    "makePath", 
    "pdc"
  ]
}

### items.components.path_builder._SEPARATOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.components.path_builder.init

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.components.path_builder.makeIndexes

- Kind: function
- Signature: (path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.components.path_builder.makePath

- Kind: function
- Signature: (*indexes)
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

- items.components.path_builder — IMPORTS → persistent_data_cache_common (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:43Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 1 relationships.
