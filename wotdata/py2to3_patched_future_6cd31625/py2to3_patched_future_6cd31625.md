# py2to3.patched_future runtime API

- Module: py2to3.patched_future
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:34Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### py2to3.patched_future

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "TYPE_CHECKING", 
    "absolute_import", 
    "with_metaclass"
  ]
}

### py2to3.patched_future.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### py2to3.patched_future.with_metaclass

- Kind: function
- Signature: (meta, *bases)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "meta"
    ], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/common/py2to3/patched_future.py", 
    "first_line": 9, 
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

No relationships recorded yet.

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:34Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 0 relationships.
