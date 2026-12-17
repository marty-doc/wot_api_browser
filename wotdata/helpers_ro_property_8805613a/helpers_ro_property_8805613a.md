# helpers.ro_property runtime API

- Module: helpers.ro_property
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:50:50Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### helpers.ro_property

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ROPropertyMeta", 
    "getMethod"
  ]
}

### helpers.ro_property.ROPropertyMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.type"
  ]
}

### helpers.ro_property.getMethod

- Kind: function
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/helpers/ro_property.py", 
    "first_line": 1, 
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

- helpers.ro_property.ROPropertyMeta — INHERITS → __builtin__.type (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:50:50Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 1 relationships.
