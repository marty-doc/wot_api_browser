# gui.wgnc.wgnc_helpers runtime API

- Module: gui.wgnc.wgnc_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:49:48Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### gui.wgnc.wgnc_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "LOG_ERROR", 
    "parseSize"
  ]
}

### gui.wgnc.wgnc_helpers.LOG_ERROR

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

### gui.wgnc.wgnc_helpers.parseSize

- Kind: function
- Signature: (sizeStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "sizeStr"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/wgnc_helpers.py", 
    "first_line": 4, 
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

No relationships recorded yet.

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:49:48Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 0 relationships.
