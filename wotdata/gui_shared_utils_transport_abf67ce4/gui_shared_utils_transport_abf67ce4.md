# gui.shared.utils.transport runtime API

- Module: gui.shared.utils.transport
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:47:55Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### gui.shared.utils.transport

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.utils.transport.z_dumps

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "obj", 
      "protocol", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-1", 
      "1"
    ], 
    "filename": "scripts/client/gui/shared/utils/transport.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.transport.z_loads

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/transport.py", 
    "first_line": 21, 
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

- gui.shared.utils.transport — IMPORTS → future.moves.pickle (Runtime module namespace reference)
- gui.shared.utils.transport — IMPORTS → zlib (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:47:55Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 2 relationships.
