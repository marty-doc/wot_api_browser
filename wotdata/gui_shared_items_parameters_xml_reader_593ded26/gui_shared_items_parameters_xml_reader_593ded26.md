# gui.shared.items_parameters.xml_reader runtime API

- Module: gui.shared.items_parameters.xml_reader
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:46:24Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### gui.shared.items_parameters.xml_reader

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonusTypes"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/xml_reader.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.xml_reader.iteritems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.shared.items_parameters.xml_reader.read

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/xml_reader.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.items_parameters.xml_reader — IMPORTS → resource_helper (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:46:24Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 1 relationships.
