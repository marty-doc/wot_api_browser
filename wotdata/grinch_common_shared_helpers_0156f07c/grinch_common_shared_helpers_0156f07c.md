# grinch_common.shared_helpers runtime API

- Module: grinch_common.shared_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:00Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### grinch_common.shared_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "absolute_import", 
    "safeWeakProxy", 
    "splitVehiclePresentPoints", 
    "typing", 
    "weakref"
  ]
}

### grinch_common.shared_helpers.safeWeakProxy

- Kind: function
- Signature: (entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/common/grinch_common/shared_helpers.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.shared_helpers.splitVehiclePresentPoints

- Kind: function
- Signature: (presents)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "presents"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/common/grinch_common/shared_helpers.py", 
    "first_line": 16, 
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

- grinch_common.shared_helpers — IMPORTS → typing (Runtime module namespace reference)
- grinch_common.shared_helpers — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:00Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 2 relationships.
