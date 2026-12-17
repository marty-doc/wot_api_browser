# items.components.path_builder runtime API

- Module: items.components.path_builder
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:58:05Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### items.components.path_builder

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/path_builder.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.path_builder.makeIndexes

- Kind: function
- Signature: (path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "path"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/common/items/components/path_builder.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.path_builder.makePath

- Kind: function
- Signature: (*indexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/common/items/components/path_builder.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- items.components.path_builder — IMPORTS → persistent_data_cache_common (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:58:05Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 1 relationships.
