# gui.shared.items_parameters.xml_reader runtime API

- Module: gui.shared.items_parameters.xml_reader
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:28Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### gui.shared.items_parameters.xml_reader

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_SIMPLIFIED_COEFFICIENTS_PATH", 
    "_getBonusTypesGenerator", 
    "absolute_import", 
    "iteritems", 
    "read", 
    "resource_helper"
  ]
}

### gui.shared.items_parameters.xml_reader._SIMPLIFIED_COEFFICIENTS_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.xml_reader._getBonusTypesGenerator

- Kind: function
- Signature: (bonusTypes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.items_parameters.xml_reader.iteritems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.items_parameters.xml_reader.read

- Kind: function
- Signature: ()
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

- gui.shared.items_parameters.xml_reader — IMPORTS → resource_helper (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:28Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 1 relationships.
