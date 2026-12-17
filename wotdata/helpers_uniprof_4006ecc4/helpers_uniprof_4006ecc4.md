# helpers.uniprof runtime API

- Module: helpers.uniprof
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:51:00Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### helpers.uniprof

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BigWorld", 
    "_IS_REGION_SUPPORTED", 
    "_isRegionSupported", 
    "absolute_import", 
    "enterToRegion", 
    "exitFromRegion", 
    "regionDecorator", 
    "regions"
  ]
}

### helpers.uniprof._IS_REGION_SUPPORTED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### helpers.uniprof._isRegionSupported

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
    "filename": "scripts/client/helpers/uniprof/__init__.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.uniprof.enterToRegion

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "label", 
      "color"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.uniprof.exitFromRegion

- Kind: function
- Signature: (label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "label"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.uniprof.regionDecorator

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "label", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "wrap"
    ], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 49, 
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

- helpers.uniprof — IMPORTS → BigWorld (Runtime module namespace reference)
- helpers.uniprof — IMPORTS → helpers.uniprof.regions (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:51:00Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 2 relationships.
